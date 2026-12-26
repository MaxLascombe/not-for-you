#!/usr/bin/env python3
"""Turn the site guides (references/sites/*.md) into files the setup can import.

The guides are the single source of truth: this parses their code blocks rather
than keeping a second copy of the values. Standard library only.

  build_config.py --out ~/Downloads/kill-the-feed --sites instagram,youtube
"""
import argparse
import plistlib
import re
import sys
import uuid
from pathlib import Path

GUIDES = Path(__file__).resolve().parent.parent / "references" / "sites"
WEBSTORE = "https://clients2.google.com/service/update2/crx"
EXTENSIONS = {
    "AdGuard": "bgnkhhnnamicmpeenaelnjfhikgbkllg",
    "LeechBlock NG": "blaaajhemilngeeffpbfkdjjoefldkok",
}
BUNDLES = {
    "chrome": "com.google.Chrome",
    "arc": "company.thebrowser.Browser",
    "edge": "com.microsoft.Edge",
}
UP_NEXT = "ytd-watch-next-secondary-results-renderer"


def section(text, number):
    m = re.search(rf"^## Part {number}\b.*?$(.*?)(?=^## |\Z)", text, re.M | re.S)
    if not m:
        raise ValueError(f"no '## Part {number}' section")
    return m.group(1)


def ticked(text, label):
    """Backticked values on the '**label:**' line, ignoring any trailing (aside)."""
    m = re.search(rf"\*\*{re.escape(label)}:\*\*(.*)", text)
    if not m:
        raise ValueError(f"no '{label}' line")
    return re.findall(r"`([^`]+)`", m.group(1).split(" (")[0])


def parse(path):
    text = path.read_text(encoding="utf-8")
    part4, part5 = section(text, 4), section(text, 5)
    site = {"cosmetic": [], "paths": [], "redirect": None}
    for lang, body in re.findall(r"^```(\w*)\n(.*?)^```", part4, re.M | re.S):
        lines = [line.strip() for line in body.splitlines() if line.strip()]
        if lang or not lines:
            continue  # e.g. Instagram's ```js console probe
        if any("##" in line for line in lines):
            site["cosmetic"] += lines
        elif all(line.startswith("https://") for line in lines):
            site["redirect"] = lines[0]
        else:
            site["paths"] += lines
    if not site["redirect"]:
        m = re.search(r"redirect to[^`\n]*`(https://[^`]+)`", part4, re.I)
        site["redirect"] = m.group(1) if m else None
    if not site["cosmetic"] or not site["paths"]:
        raise ValueError("Part 4 needs both cosmetic filters and path blocks")
    site["urlblocklist"] = ticked(part5, "URLBlocklist")
    site["safari"] = ticked(part5, "Safari Restricted / iPhone NEVER ALLOW")
    return site


def cosmetic_file(sites, engine, up_next):
    out = []
    for name, site in sites.items():
        out.append(f"! {name}")
        for rule in site["cosmetic"]:
            if engine == "adguard" and ":matches-path(" in rule:
                continue
            if engine == "ubo" and rule.startswith("[$"):
                continue
            if UP_NEXT in rule and not up_next:
                continue
            out.append(rule)
    return "\n".join(out) + "\n"


def leechblock_file(sites):
    """LeechBlock 'Import Options from Text File' format (key=value lines).

    times/days matter: a LeechBlock set with no time period never blocks, and the
    default days are Mon-Fri. days is a bitmask, so 127 is all seven.
    """
    out = [f"numSets={max(len(sites), 1)}"]
    for i, (name, site) in enumerate(sites.items(), 1):
        out += [
            f"setName{i}={name}",
            f"sites{i}={' '.join(site['paths'])}",
            f"times{i}=0000-2400",
            f"days{i}=127",
            f"activeBlock{i}=true",
        ]
        if site["redirect"]:
            out.append(f"blockURL{i}={site['redirect']}")
    return "\n".join(out) + "\n"


def profile(browser, payload, purpose):
    """macOS configuration profile. Chromium ignores these policies when they are
    only written with `defaults write`; a profile makes them mandatory."""
    bundle = BUNDLES[browser]
    ident = f"local.kill-the-feed.{browser}.{purpose}"

    def uid(s):
        return str(uuid.uuid5(uuid.NAMESPACE_URL, s)).upper()

    return plistlib.dumps({
        "PayloadType": "Configuration",
        "PayloadVersion": 1,
        "PayloadIdentifier": ident,
        "PayloadUUID": uid(ident),
        "PayloadDisplayName": f"Kill the feed: {browser} {purpose}",
        "PayloadScope": "System",
        "PayloadContent": [{
            "PayloadType": bundle,
            "PayloadVersion": 1,
            "PayloadIdentifier": f"{ident}.policy",
            "PayloadUUID": uid(f"{ident}.policy"),
            "PayloadDisplayName": f"{browser} policy",
            **payload,
        }],
    })


def names(value):
    return [v.strip().lower() for v in value.split(",") if v.strip()]


def main():
    available = sorted(p.stem for p in GUIDES.glob("*.md"))
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", required=True, type=Path)
    ap.add_argument("--sites", type=names, default=available,
                    help=f"comma-separated; default all ({','.join(available)})")
    ap.add_argument("--up-next", action="store_true",
                    help="also hide YouTube's 'Up next' rail")
    ap.add_argument("--door", choices=sorted(BUNDLES),
                    help="door browser: write a profile force-installing the extensions")
    ap.add_argument("--block", type=names, default=[],
                    help="other Chromium browsers to block the sites in, e.g. chrome,edge")
    args = ap.parse_args()

    for bad in set(args.sites) - set(available):
        ap.error(f"no guide for {bad!r}; have {', '.join(available)}")
    for bad in set(args.block) - set(BUNDLES):
        ap.error(f"unknown browser {bad!r}; have {', '.join(BUNDLES)}")
    if args.door in args.block:
        ap.error("the door browser can't also be blocked: that kills the kept parts too")

    sites = {}
    for name in args.sites:
        try:
            sites[name] = parse(GUIDES / f"{name}.md")
        except ValueError as e:
            sys.exit(f"{name}.md: {e}")

    files = {
        "adguard-user-rules.txt": cosmetic_file(sites, "adguard", args.up_next),
        "ubo-filters.txt": cosmetic_file(sites, "ubo", args.up_next),
        "leechblock-options.txt": leechblock_file(sites),
        "safari-restricted.txt":
            "\n".join(u for s in sites.values() for u in s["safari"]) + "\n",
    }
    if args.door:
        files[f"{args.door}-extensions.mobileconfig"] = profile(args.door, {
            "ExtensionInstallForcelist":
                [f"{i};{WEBSTORE}" for i in EXTENSIONS.values()]}, "extensions")
    for browser in args.block:
        files[f"{browser}-block.mobileconfig"] = profile(browser, {
            "URLBlocklist": [u for s in sites.values() for u in s["urlblocklist"]]}, "block")

    args.out.mkdir(parents=True, exist_ok=True)
    for name, body in files.items():
        data = body if isinstance(body, bytes) else body.encode()
        (args.out / name).write_bytes(data)
        print(args.out / name)


if __name__ == "__main__":
    main()

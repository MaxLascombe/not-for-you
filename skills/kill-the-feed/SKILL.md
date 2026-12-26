---
name: kill-the-feed
description: Set up the feed-blocking system on the user's Mac and iPhone with computer use - install and configure AdGuard and LeechBlock, block Instagram, LinkedIn, Facebook, Bluesky and YouTube feeds while keeping DMs, jobs, search and subscriptions, set up Screen Time, and hand the passcode to an accountability partner. Use whenever the user wants to block or quit feeds, Reels, Shorts or doomscrolling, set up a new Mac, browser or phone "the way I like it" for social media, add a site to the block, or repair a feed that came back or a kept page that got blocked.
---

# Kill the feed

Set up a self-binding block on algorithmic feeds. Do the work yourself wherever a tool allows it, and make the few steps only a person can do as small as possible.

## The design

- **iPhone = the lock.** Sites and apps fully blocked with Screen Time, under a passcode only the user's partner knows.
- **Mac = friction.** One "door" browser where feeds are dead but the useful parts work. Every other browser blocks the sites entirely.

| Site | Killed on the Mac | Kept on the Mac |
|---|---|---|
| Instagram | feed, Reels, Explore grid | DMs, search, profiles |
| LinkedIn | home feed | messaging, jobs, network, profiles |
| Facebook | News Feed, Reels, Watch, Stories | Messenger, Marketplace, Events |
| Bluesky | Following, Discover, Feeds | DMs, notifications, search, profiles |
| YouTube | home, Shorts, anything not allowed back | subscriptions, search, videos, channels, playlists |

Don't trade this design away for convenience. In particular, never whole-domain block a site in the door browser: it takes the kept parts too.

## Rules that protect the user

- **Lock last.** Set no passcode until everything has been tested. Locking early strands the user with a broken setup.
- **Never learn the passcode.** The partner types it, on the device, with the user looking away. Before that step, stop taking screenshots and don't resume until they say it's done. Don't ask for it, suggest one, or type it. The same goes for the Mac login password and any site login: the user types those.
- **Back up before importing.** LeechBlock's import replaces all existing settings.
- **Report honestly.** Something is done when you saw its test pass, not when you clicked the button.

## 1. Ask once, up front

Work out what you can by looking (installed browsers, macOS version), then ask only what's left, in one message:

1. Which browser is the door? (Arc, Chrome and Edge are scripted. Firefox works, using uBlock Origin.)
2. All five sites, or a subset?
3. YouTube on the iPhone: fully blocked or untouched? iOS can't hide just the home feed, so there's no middle option.
4. Messenger on the iPhone: keep or block?
5. Hide YouTube's "Up next" rail? (Recommended.)
6. Is the partner reachable today? If not, do everything else and leave the lock for later.

## 2. Check your tools

Clicks happen on the user's Mac, so the config files have to be on that Mac too.

- **Computer use**: needed for System Settings. If it isn't available, say so and offer to guide the user through the clicks instead.
- **Shell on the Mac**: used to run the config script. If your shell is somewhere else, get the files onto the Mac first or give the user the command to run.
- **Browsers are usually view-only to computer use**, and browser-automation tools generally can't operate the Chrome Web Store or extension settings pages. Expect the user to do those few clicks. Give them one click at a time, then check the result with a screenshot. If your tools do allow the clicks, do them yourself.

Don't try to get round a blocked click with scripting or by editing browser profile files.

## 3. Generate the config

```
python3 scripts/build_config.py --out ~/Downloads/kill-the-feed \
  --sites instagram,linkedin,facebook,bluesky,youtube \
  --door arc --block chrome,edge --up-next
```

Run it from this skill's folder. Set the flags from the answers; `--block` takes the installed Chromium browsers that are *not* the door. For a Firefox door, omit `--door`. It reads `references/sites/*.md`, so never retype rules by hand.

## 4. Set up the Mac

Follow `references/mac.md`: extensions, imports, other browsers, Safari, tests.

## 5. Set up the iPhone

Follow `references/iphone.md`: delete apps, block websites, limit apps, tests.

## 6. Lock it

Only once both sets of tests pass. Follow "The lock" in `references/iphone.md`.

## 7. Report

Give a short table of site × (door browser, other browsers, iPhone) marked tested, not tested, or failed. Then list anything left to do and whether the lock is on. Mention that the door browser is friction by design, not a lock.

## Repairs and additions

- **A feed came back or a kept page is blocked:** see Troubleshooting in `references/mac.md`, and that site's guide.
- **Values changed:** edit the site's guide, rerun the script and re-import. Don't patch only the browser, or the next setup brings the bug back.
- **New site:** add `references/sites/<site>.md` using the headings of an existing guide (Parts 2-5; the script fails loudly if a piece is missing), add it to the table above, then rerun.
- **The user keeps getting round the iPhone lock:** `references/nuclear.md`. It wipes the phone, so never start it unprompted.

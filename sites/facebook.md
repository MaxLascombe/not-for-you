# Facebook — block values

The site-specific values to plug into the method in the [main README](../README.md). Each heading maps to a Part there.

_Modelled on the [Instagram guide](instagram.md), since that setup holds up. Same shape: the phone is fully dark, and on the Mac the feed, Reels and the discovery surface are gone while messages and search keep working._

## What to block vs keep

- **iPhone (Tier 1):** everything. Facebook is fully dark.
  ⚠️ **Messenger is a separate domain** (`messenger.com`) and a separate app. Blocking Facebook does **not** block Messenger. To match Instagram exactly (where the phone loses DMs too), add `messenger.com` to Part 2. If Messenger is how people reach you, leave it out.
- **Mac (Tier 2):** kill the **home feed, Reels, Watch/Video, Stories and the groups feed**. Keep **Messages** (`/messages`) **and search**, plus Marketplace, Events, profiles and individual groups.

**How this differs from Instagram, and why it's easier.** On Instagram, search and the Explore grid are the same page, so the grid has to be hidden cosmetically. Facebook keeps them apart: search lives at `/search/…`, and the discovery surfaces (Watch, Reels, Stories, the groups feed) each have **their own URL**. So most of Facebook gets **path-blocked**, and the only cosmetic rule that matters is the one for the home feed, which (as on Instagram) lives at the site **root**.

| Surface | URL | Verdict | Tool |
|---|---|---|---|
| Home feed + Stories tray + composer | `/`, `/home.php` | **Hide** | page-scoped cosmetic rule |
| Watch / Video | `/watch` | **Block** | path block |
| Reels | `/reel/…`, `/reels` | **Block** | path block |
| Stories player | `/stories/…` | **Block** | path block |
| Groups feed ("Your groups") | `/groups/feed` | **Block** | path block |
| Messages | `/messages/…` | **Keep** (redirect target) | — |
| Search | `/search/…` | **Keep** | — |
| Profiles, individual groups, Marketplace, Events | various | **Keep** | — |

## Part 2 — iPhone website block (NEVER ALLOW list)

Add both:
- `https://www.facebook.com`
- `https://facebook.com`

To match Instagram (phone fully dark, messages included), also add:
- `https://www.messenger.com`
- `https://messenger.com`

## Part 3 — iPhone app block

- Category: **Social**, the same as Instagram. **If you already have a Social App Limit for Instagram, Facebook is already covered.** You don't need a new limit.
- ⚠️ The Social category also catches the **Messenger** app. That matches Instagram (no DMs on the phone). If you want to keep Messenger on your phone, use an individual app limit for Facebook instead. That needs the app installed to pick it and resets on reinstall, so lean on Parts 1–2.

## Part 4 — Mac feed-killer

**Home feed: page-scoped cosmetic rule.** Hide the whole main column, but **only on the home page**. On `/` that column holds the composer, the Stories/Reels tray and the feed, and nothing you're keeping. The left nav (Messages, Marketplace, Groups…) and the right-hand contacts list stay, so you can still open chats from home.

Facebook marks the main column with `role="main"`, an ARIA attribute for screen readers. Its class names are machine-generated and change constantly, but ARIA roles don't, which makes this selector durable. Use the block for the extension you installed in 4.1.

**AdGuard** (Chrome / Arc):
```
[$path=/^\/(home\.php)?(\?|$)/]www.facebook.com##div[role="main"]
```

**uBO** (Firefox):
```
www.facebook.com##div[role="main"]:matches-path(/^\/(home\.php)?(\?|$)/)
```

Reading the scope: the regex matches `/`, `/?anything` and `/home.php`, and nothing else. **Why scope it at all:** every Facebook page has a `role="main"` column, and on a profile or a group page that column *is* the content you want. Unscoped, this rule would blank all of Facebook, Messages included. This is the same lesson as Instagram's Explore rules: the page scope is what makes the rule safe.

**Nav links: unscoped cosmetic rules.** These remove the Video and Reels shortcuts so there's nothing to click. Facebook writes some of its links as absolute URLs (`https://www.facebook.com/watch/`) and some as relative ones (`/watch/`), so each target gets both forms:
```
www.facebook.com##a[href*="facebook.com/watch"]
www.facebook.com##a[href^="/watch"]
www.facebook.com##a[href*="facebook.com/reel"]
www.facebook.com##a[href^="/reel"]
```
_These also hide Reel thumbnails on profiles and in search results. That's deliberate: Reels are dead here, and those links would only bounce you to Messages anyway._

**Path blocks** (LeechBlock NG):
```
facebook.com/watch
facebook.com/reel/
facebook.com/reels
facebook.com/stories
facebook.com/groups/feed
```
Set this block set's **"Redirect to this URL instead"** to `https://www.facebook.com/messages/`, so a stray Reels or video click drops you in your messages instead of on a block page. LeechBlock matches by **prefix**, so `facebook.com/watch` already covers `/watch/?v=…` and `/watch/live/…`.

_The Reels lines are `reel/` and `reels` rather than a bare `reel`. A bare prefix would also catch any profile whose username starts with "reel…" (`facebook.com/reelestate`). `watch` has the same theoretical problem, but Facebook reserves that word as a path, so it's fine._

⚠️ **Do not path-block `facebook.com/messages`** (it's the redirect target, so blocking it causes a loop), **`facebook.com/search`**, or the bare `facebook.com/groups` (that takes every group with it; `groups/feed` is only the algorithmic one).

**Keep reachable** (do NOT block): `/messages`, `/search/…`, `/marketplace`, `/events`, profiles, individual groups (`/groups/<name>`), and the whole `messenger.com` domain.

**4.4 test for this site:** open `facebook.com` → **the middle column is blank**; the left nav and contacts are still there. ✅ Click **Messages** → your chats load and you can send one. ✅ Search a friend's name → results appear and their profile opens **with their posts showing** (this proves the home rule stayed scoped). ✅ Visit `facebook.com/watch` and `facebook.com/reels` → you land in Messages. ✅ Open one of your groups → its posts show. ✅

### Checking the selectors yourself (30 seconds)

_These rules haven't yet been checked against a logged-in Facebook. The only live check so far was a logged-out page on 2026-12-13, which confirmed that the Video nav link uses an absolute `https://www.facebook.com/watch/` href (which is why the rules cover both forms). Facebook reshuffles its markup often, so when something looks off, run this probe instead of guessing._

Log in, open the home page, press **⌥⌘J** for the console, and paste:

```js
(() => {
  const main = document.querySelectorAll('[role="main"]');
  const links = [...new Set([...document.querySelectorAll('a[href]')]
    .map(a => a.getAttribute('href'))
    .filter(h => /watch|reel|stories|video|groups\/feed|feeds|messages|search/.test(h))
    .map(h => h.split('?')[0]))];
  return { path: location.pathname, mainColumns: main.length, feeds: document.querySelectorAll('[role="feed"]').length, links };
})()
```

What healthy looks like:
- **`mainColumns: 1`** on the home page. That's the column the home rule hides. If it's `0`, Facebook dropped the role. Fall back to `div[role="feed"]` in the same page-scoped rule (it hides the posts but leaves the Stories tray).
- **`links`** shows where Video, Reels and Stories now live. If a discovery surface has moved to a new path (e.g. `/video/`), add it to the path blocks and the nav-link rules.
- Run it again on a **profile** with the rules on. The page should still show posts. If it's blank, the scope regex is matching more than the home page, so check you pasted it exactly.

## Part 5 — whole-domain values (for browsers you DON'T use for Facebook)

- **URLBlocklist:** `facebook.com`, `*://*.facebook.com/*` (add `messenger.com`, `*://*.messenger.com/*` only if you're killing Messenger too)
- **Safari Restricted / iPhone NEVER ALLOW:** `https://www.facebook.com`, `https://facebook.com`
- **NextDNS / hosts (nuclear):** `facebook.com`, `www.facebook.com`, `m.facebook.com`, `connect.facebook.net`
  ⚠️ **Never** `fbcdn.net`. It's shared Meta infrastructure, and blocking it breaks Messenger and WhatsApp.
  ⚠️ Blocking `connect.facebook.net` also breaks **"Log in with Facebook"** on third-party sites. Drop it from the list if you rely on that anywhere.
  ⚠️ A whole-domain block on `facebook.com` can break `messenger.com`, which uses Facebook endpoints for sign-in. If Messenger matters, use the Part 4 feed-killer instead of a domain block.

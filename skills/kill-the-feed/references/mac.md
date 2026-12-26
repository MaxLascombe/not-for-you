# Mac setup

Files below are the ones `scripts/build_config.py` wrote.

## 1. Extensions in the door browser

**Chrome, Arc, Edge:** AdGuard and LeechBlock NG. (Classic uBlock Origin no longer runs on Chromium, and uBO Lite can't take these custom rules.)
**Firefox:** uBlock Origin and LeechBlock NG, from addons.mozilla.org.

Two ways to install on Chromium:

- **Store pages (default).** The user clicks Add on each:
  - https://chromewebstore.google.com/detail/bgnkhhnnamicmpeenaelnjfhikgbkllg (AdGuard)
  - https://chromewebstore.google.com/detail/blaaajhemilngeeffpbfkdjjoefldkok (LeechBlock NG)
- **Profile (optional, harder to remove).** Install `<door>-extensions.mobileconfig` as described under "Installing a profile". The extensions install themselves and can't be switched off from the extensions page. Offer it, and explain that the browser will then say it is managed.

Then have the user sign in to every site **before** importing LeechBlock's settings. YouTube's sign-in passes through addresses that aren't on its allow list.

## 2. AdGuard rules

1. On Chrome 138 or later: extensions page → AdGuard → Details → turn on **Allow user scripts**. AdGuard's User rules tab asks for this.
2. AdGuard → Settings → **User rules** → **Import** → `adguard-user-rules.txt`. This merges with existing rules.
3. Check that the rules are listed and user rules are switched on.

Firefox: uBlock Origin → Dashboard → **My filters** → paste `ubo-filters.txt` → Apply changes.

## 3. LeechBlock settings

1. LeechBlock → Options → **General** tab. If any block set is already in use, click **Export Options to Text File** first and tell the user where the backup went. Importing replaces every set.
2. Choose `leechblock-options.txt` in the file picker, then **Import Options from Text File**.
3. Click **Save Options**. The import only fills in the form, so skipping this loses it.
4. Check one set: it should show times `0000-2400` with all seven days ticked. A LeechBlock set with no times never blocks, and new sets default to weekdays only, so sets made by hand need both.

## 4. Test the door browser

Look at each page yourself with a screenshot. The user may need to navigate.

| Open | Expect |
|---|---|
| instagram.com | no feed; DMs work |
| instagram.com/reels/ | lands in DMs |
| instagram.com/explore/ | search box, no grid; a search gives results; a profile still shows its posts |
| linkedin.com | lands in Messaging; Jobs works |
| facebook.com | no feed; Messenger and Marketplace work |
| facebook.com/watch | block page |
| bsky.app | no feed; bsky.app/messages works |
| bsky.app/feeds | lands in DMs |
| youtube.com | lands on Subscriptions; search, a video and a channel work |
| youtube.com/shorts | lands on Subscriptions |

## 5. Block the other Chromium browsers

Install each `<browser>-block.mobileconfig`, then quit and reopen that browser. Check `chrome://policy` (`arc://policy`, `edge://policy`) → Reload policies: `URLBlocklist` should be listed with level **Mandatory** and no error. Then open a blocked site.

Never install a block profile for the door browser. Arc's policy support is partial, so trust the test rather than the install.

`defaults write <bundle> URLBlocklist ...` doesn't do this job: Chromium treats settings written that way as recommended, and this policy only works as mandatory.

### Installing a profile

1. Tell the user what the profile does, then open it: `open <file>.mobileconfig`. macOS only queues it for review.
2. System Settings → search "Device Management" (called Profiles on older versions) → double-click the profile → Install.
3. The user types their Mac password.

To undo, remove it from the same screen.

## 6. Safari

System Settings → Screen Time (turn it on if needed; **no passcode yet**) → Content & Privacy → on → Web Content settings → **Limit Adult Websites** → Customize → under **Restricted**, add every line of `safari-restricted.txt`. Labels move between macOS versions, so go by what's on screen.

Test: each site is refused in Safari. Firefox, if installed and not the door, isn't covered by any of this; say so and ask whether to remove it.

## Troubleshooting

- **Nothing in LeechBlock blocks:** times or days are empty, or Save Options was skipped.
- **A feed came back:** the site changed its markup. Inspect the feed, find a stable hook (`role`, `data-testid`, `href`, not a generated class name), and update the site's guide. Instagram's guide has a console probe for this.
- **A page bounces forever:** the redirect target is itself blocked. Add it as a `+` exception.
- **A kept page is blocked:** add its path as a `+` line. If the whole site is blocked, a block profile is on the door browser.
- **A cosmetic rule hides too much:** use `:has(> a…)` rather than `:has(a…)`, and scope it to one page (`[$path=…]` in AdGuard, `:matches-path(…)` in uBO).
- **Give up on a site's kept part entirely:** block its whole domain using the NextDNS values in Part 5 of its guide. In NextDNS, add them to the Denylist, install the macOS profile, turn on Block bypass methods, and point each browser's Secure DNS at the NextDNS address. Mind the "never block" warnings in the guides.

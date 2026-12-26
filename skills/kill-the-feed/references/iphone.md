# iPhone setup and the lock

If the iPhone Mirroring app is set up on the Mac, try driving the phone through it with computer use. It isn't available everywhere, and some screens may not work through it. Otherwise guide the user one screen at a time and ask what they see.

Skip YouTube throughout unless the user chose to block it on the phone.

## 1. Prepare

- Settings → name → Find My → Find My iPhone is **on**.
- Delete the app for every site. Confirm with the user before deleting; drafts stored only in an app are lost.

## 2. Block the websites (the most important step)

1. Settings → Screen Time → turn on. **No passcode yet.**
2. Content & Privacy Restrictions → **on**.
3. Content Restrictions → Web Content → **Limit Adult Websites**.
4. Under **NEVER ALLOW**, add every entry from Part 2 of each chosen site's guide. Add the `messenger.com` entries only if the user chose to block Messenger.

Test: each site is refused in Safari **and** in another browser. If one loads, it's probably under Always Allow. If only other browsers load it, step 2 is off.

## 3. Limit the apps

App Limits → Add Limit → tick categories → 1 minute → **Block at End of Limit on**.

| Category | Covers |
|---|---|
| Social | Instagram, Facebook, Bluesky, and Messenger |
| Business | LinkedIn, usually. Check where it appears. |
| Entertainment | YouTube, but also Netflix and similar |

Category limits work without the app installed and survive reinstalling. If a category is too broad (keeping Messenger, Netflix or work apps), use an individual app limit. That needs the app installed to select it and resets on reinstall, so the website block does the real work.

## The lock

Only after the Mac and iPhone tests pass, with the partner present.

1. **Recommended:** Family Sharing with the partner as organizer, which closes the factory-reset escape.
2. **Stop taking screenshots.** Tell the user you've stopped.
3. iPhone: Settings → Screen Time → **Lock Screen Time Settings**. The partner types a code the user doesn't see.
4. When asked for a recovery Apple ID, the partner enters **their own**, or cancels if using Family Sharing. Never the user's: they could then reset the code themselves.
5. Mac: System Settings → Screen Time → Lock Screen Time Settings. The partner types the same code.
6. Resume only when the user says the code is entered and off screen.

Final test, by the user without the code:

- Changing Web Content asks for the passcode.
- Every site is still refused, in Safari and another browser, on the phone and in Mac Safari.
- App limits can't be raised, and there's no "Ignore Limit".
- The door browser still works.

If something is broken after locking, the partner unlocks, you fix it, and they lock it again.

The weak point is the partner being talked round. Say so, and suggest they agree now on what the partner will say at midnight.

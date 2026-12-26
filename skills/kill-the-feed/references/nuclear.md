# Nuclear option: supervised iPhone with locked DNS

For someone who keeps getting round the Screen Time lock. It makes the DNS block impossible to switch off and the profile removable only with a password the partner holds.

**It erases the phone.** Before starting, get the user's explicit go-ahead and confirm a recent backup exists. Allow 45-60 minutes. The user should do the erase step themselves.

Needs a Mac, Apple Configurator, iMazing Profile Editor, and a NextDNS config with every site's NextDNS values (Part 5 of each guide) on the Denylist.

1. **Supervise.** Back up. Apple Configurator → connect by cable → Prepare → Manual, don't enrol in MDM, tick Supervise devices. Let it erase, then restore. Settings → General → VPN & Device Management should say the phone is supervised.
2. **Build the profile** in iMazing Profile Editor:
   - DNS Settings: `https://dns.nextdns.io/<id>`, with **Prohibit Disablement** on.
   - Restrictions: turn off Allow Erase All Content and Settings, and Allow adding VPN configurations.
   - General → Security → removal **With Authorization**. The partner types the password, with your screenshots stopped.
3. **Install and test.** The profile can't be removed without the password, the DNS switch is greyed out, and with Wi-Fi off both the app and Safari fail to reach each site.

Known limits:

- A cabled DFU restore still wipes supervision. Keeping Activation Lock under the partner's Apple ID softens that.
- NextDNS's own profile combined with Prohibit Disablement can fail to load on some iOS versions. If DNS stops working, test with the flag off, or use a plain DoH profile.
- The partner can still be talked into giving up the password.

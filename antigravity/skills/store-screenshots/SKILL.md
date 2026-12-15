---
version: 0.3.0
name: store-screenshots
description: |
  Make App Store and Google Play screenshots from the app's real screens: each screen framed on a background made with ImagineArt, one short headline set exactly, exported at the sizes each store accepts and saved with clear names. Use when: "app store screenshots", "play store screenshots", "store listing images", "screenshots with captions", "feature graphic". NOT for: the app icon (use app-icons), a landing page image (use hero-images), ads or social posts (use ads-create or social). Skills named here that are not installed are not part of this plugin: say so instead of calling them.
---

# Store screenshots

The app's real screens, framed and captioned, on a background made with ImagineArt, composed on this
machine at the exact sizes each store accepts. The screens are never generated: a store screenshot must
show the real app. Follow `references/imagineart-tools.md` for every hand-off; sizes and limits are in
`references/store-sizes.md`, and the layout and the composing script in `references/compose.md`.

## Before anything: the ImagineArt tools

If `generate_image` is not available in this conversation, tell the user to connect ImagineArt: sign in to the ImagineArt plugin's connection (in Antigravity, `/plugin`, expand imagineart, Sign in; in Claude Code, `/mcp`), or install the ImagineArt plugin from their agent's marketplace, then stop.

## 1. Gather the screens, then ask only what is missing

Look before asking: screenshots already in the repo (`fastlane/screenshots`, `screenshots/`, `docs/`), the
app name, brand colours and font files in the project. Simulator or device captures the user gives are used
as they are.

Ask once for what is still unknown:

- **The screens**, 3 to 6, in order. Without real captures, stop and say how to take them (Simulator
  `Cmd+S`, `xcrun simctl io booted screenshot`, Android `adb exec-out screencap -p > screen.png`).
- **One headline per screen**, 2 to 5 words, the benefit not the feature. Offer drafts from the screens
  and let the user edit them.
- **Stores and devices**, if not clear. Default: iPhone 1206 × 2622, and Play phone 1080 × 1920 when the
  project has Android.

## 2. Show the plan and the cost, then wait

- One row per screenshot: order, screen file, headline, output file names.
- The background: one prompt in the brand palette, "abstract, soft gradient shapes, no text, no device, no
  people", one image (or one per screen as a batch if the user wants each different).
- The sizes per store from `references/store-sizes.md`.
- The cost: 1 image (or N), and the balance from `get_balance`. The framing and text cost nothing.

Ask: "Make the background and compose N screenshots now?" Generate nothing before a yes.

## 3. Make the background, then compose

1. `generate_image` with the background prompt at 9:16 (2:3 or 3:4 for iPad), model unset unless the user
   names one. Save it (see "Getting the files into the project").
2. Compose each screenshot with the script in `references/compose.md`: background cropped to fill, the
   headline at the top in the project's font, the real screen below it in a rounded frame with a soft
   shadow. Make the lead size first, check it, then the other sizes from the same inputs.
3. Export PNG or JPEG with no alpha channel, at the exact pixel sizes. Name files
   `<store>-<device>-<order>-<slug>.png`, for example `appstore-iphone-01-track-every-habit.png`.

## 4. Check and reply

Check every file: exact width and height, no alpha (`sips -g hasAlpha`), headline fully inside the frame,
nothing important hidden. Then reply with the files written per store and device, the credits used
(balance before and after), and what the user still does: upload them in App Store Connect and Play Console.

## Rules that protect the user

- Real screens only: never generate or alter what the app shows. Store rules require screenshots that
  reflect the app.
- No device art, logos or trademarks from Apple, Google or others; the frame is drawn, not copied.
- Headlines are the user's to approve; no claims the app cannot back ("#1", "best") unless the user has
  the source.
- Plan first, spend second. Nothing is uploaded to a store.

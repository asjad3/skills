---
version: 0.3.0
name: app-icons
description: |
  Make an app's icon set with ImagineArt: one master icon, then every size a project needs for iOS, Android (adaptive, themed and legacy), Google Play, the web favicon and a PWA manifest, saved into the project with clear names. Use when: "make an app icon", "icon set for my app", "favicon", "PWA icons", "adaptive icon", "replace the placeholder icon". NOT for: a brand logo or brand kit (use brand-kit or make-asset), store screenshots (use store-screenshots), in-app UI icons or game art (use game-sprites). Skills named here that are not installed are not part of this plugin: say so instead of calling them.
---

# App icons

One master icon made with ImagineArt, then every size the project needs, cut from that master on this
machine and saved where the project expects them. Follow `references/imagineart-tools.md` for every
hand-off; the sizes, folders and rules per platform are in `references/icon-sizes.md`.

## Before anything: the ImagineArt tools

If `generate_image` is not available in this conversation, tell the user to connect ImagineArt: sign in to the ImagineArt plugin's connection (in Antigravity, `/plugin`, expand imagineart, Sign in; in Claude Code, `/mcp`), or install the ImagineArt plugin from their agent's marketplace, then stop.

## Pick the job from the request

| The user wants | Job |
|---|---|
| A new icon from an idea, a name or a brand | New icon |
| Their own logo turned into an app icon set | From a logo (the logo always wins over a generated mark) |
| A missing size or platform added to an icon they already have | Resize only: no generation, skip to step 4 |

## 1. Read the project, then ask only what is missing

Look before asking. Find the platforms: an `.xcassets` folder or `ios/`, `android/` or `res/mipmap-*`, a web
`public/` or `static/` folder, a `manifest.json` or `site.webmanifest`, `<link rel="icon">` tags. Read the
app name from the project. A palette or brand kit already in the chat or the repo is used as given.

Then ask once, in one message, for whatever is still unknown:

- **What the icon shows:** one object, symbol or letter. It must read at 16 px, so one subject, no words.
- **Style and colours**, if no brand kit exists: flat, glossy, 3D or line, and two or three colours.
- **Platforms**, only if the project does not show them. Default: every platform the project has.

Never ask for something the user already said or the project already shows.

## 2. Show the plan and the cost, then wait

One short plan:

- the master prompt, and the model: leave it unset (the server default) unless the Android foreground
  needs transparency, then a model whose `background` list has "transparent"; a model the user names wins;
- options: 2 masters from one `generate_image_batch` call with the prompt twice (slightly varied);
- the files it will write, as a short tree;
- the cost: 2 images, and the balance from `get_balance`; for From a logo smaller than 1024 px, also one
  `enhance_image` run to bring it up to size.

Ask: "Make 2 master options now?" Generate nothing before a yes.

## 3. Make the master

`generate_image_batch` with the approved prompts, `aspect_ratio` "1:1" and, for From a logo, the uploaded
logo as `image_url`. Write the prompt as: one centred subject, the style, the palette with hex values, a solid
background colour, the subject inside the middle 60% of the frame, and "no text, no letters, no watermark,
no rounded corners, no drop shadow, no device frame". Each platform adds its own mask and shadow.

When the user picks an option, save it as `icon-master.png` (see "Getting the files into the project").
Check it is square and at least 1024 px. If smaller and `enhance_image` was not in the approved plan, ask
first, with the extra run and the balance from `get_balance`; run it only after a yes. Models often draw
a rounded tile or a margin anyway: if the corner pixels are not the background colour, crop inward until all
four corners are, then scale back to 1024 px. Do not regenerate for this.

**Check the small size before cutting:** scale the master to 16 px and 32 px and look at them. If the mark
turns to noise, say so and offer a simpler glyph (the initial letter on the brand colour) before going on.

## 4. Cut every size on this machine

No more generations. Resize the master with what is installed (`sips`, ImageMagick or Pillow; see "Local
tools"). Follow `references/icon-sizes.md` for each platform:

- **iOS:** one 1024 × 1024 PNG, full-bleed opaque background, square corners, in
  `AppIcon.appiconset/` with its `Contents.json` (keep an existing one and replace the image it names).
- **Android:** adaptive `ic_launcher_foreground` (subject on transparent, inside the 66 dp safe zone) and
  `ic_launcher_background` layers at each density, a monochrome layer, `mipmap-anydpi-v26/ic_launcher.xml`,
  the legacy `ic_launcher.png` per density, and a 512 × 512 opaque `play-store-icon.png`.
  For the foreground: the subject cut out locally when the background is one flat colour (key it out),
  otherwise the transparent master or `remove_background` (one more generation: say so in the plan). Place
  the master square at 72 of the 108 dp so the subject stays inside the safe zone. The monochrome layer is
  the subject's shape in one colour, with light inner details (a check mark, a letter) cut out as holes.
- **Web:** `favicon.ico` (16 and 32 inside), `favicon-32.png`, `apple-touch-icon.png` (180, opaque),
  `icon-192.png`, `icon-512.png` and `icon-512-maskable.png` (subject inside the centre 80%, opaque).

Write files where the project already keeps icons. Before replacing files, list which ones. Update the
manifest `icons` entries and the `<link>` tags only if the plan said so; a default framework favicon left
in place is a bug: name it.

## 5. Check and reply

Check every written file's size in pixels and that the opaque ones have no transparency
(`sips -g hasAlpha`). Then reply with:

- the tree of files written, each with its size;
- one line on the choices: model, which master, background colour;
- the credits used (balance before and after);
- what the user still has to do, if anything ("run a clean build to see it on the device").

## Rules that protect the user

- Plan first, spend second: nothing generated before a yes, nothing beyond what was agreed.
- The user's logo only with their right to use it. Never copy another app's icon or a trademark.
- Nothing is published: these are files in the project. Never say an icon was uploaded to a store.
- A size, name, folder or model the user gives wins over this skill's defaults.

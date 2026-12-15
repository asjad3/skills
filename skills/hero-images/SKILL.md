---
version: 0.3.0
name: hero-images
description: |
  Make the images for a landing page with ImagineArt: a hero, section images and a social preview image that look like one set, saved into the project as optimised files and wired into the code with sizes and alt text. Use when: "hero image for my landing page", "images for these sections", "replace the placeholder images", "og image", "background for the hero". NOT for: a background video (use video-loops), app icons or a favicon (use app-icons), ads or social posts (use ads-create or social), a page's copy or AI-answer visibility (use brand-visibility). Skills named here that are not installed are not part of this plugin: say so instead of calling them.
---

# Hero images

A matched set of landing page images made with ImagineArt, converted on this machine and wired into the
page's code. Follow `references/imagineart-tools.md` for every hand-off; how to wire images into each kind
of project is in `references/image-wiring.md`.

## Before anything: the ImagineArt tools

If `generate_image` is not available in this conversation, tell the user to connect ImagineArt: sign in to the ImagineArt plugin's connection (in Antigravity, `/plugin`, expand imagineart, Sign in; in Claude Code, `/mcp`), or install the ImagineArt plugin from their agent's marketplace, then stop.

## 1. Read the project, then ask only what is missing

Look before asking:

- **The page:** the file that renders it, its sections in order, and each placeholder image or empty slot
  (with its rendered size and aspect ratio from the CSS or layout).
- **The stack:** Next.js (`next/image`), Astro, plain HTML, React with a bundler, or something else, and the
  folder static images live in (`public/`, `static/`, `src/assets/`).
- **The look:** the palette (CSS variables, Tailwind config), fonts, and the product: what it is, who it is
  for. A brand kit in the chat is used as given.

Then ask once for what is still unknown: which sections get an image (default: the hero plus each
placeholder), the mood in a few words, and whether a real product photo or screenshot should appear (then
name the file in the plan and upload it after the yes, to pass as `image_url`).

## 2. Show the plan and the cost, then wait

- **A style line** of 30 to 60 words: medium, light, palette with hex values, mood, and "no text, no
  logos, no watermark". It is pasted unchanged into every prompt, so the set matches.
- **One row per image:** section, prompt, aspect ratio (from the slot: hero 16:9 or 21:9, mobile crops in
  mind), and the file name it will get (`hero.webp`, `feature-sync.webp`, `og-image.jpg`).
- **Options:** 2 hero candidates, 1 of each section image. The social preview image is its own 16:9
  generation cropped to 1200 × 630, only if the page has none.
- **Headroom:** where the headline sits, so the prompt leaves calm space there.
- **The cost:** the number of images, and the balance from `get_balance`.

Ask: "Make these N images now?" Generate nothing before a yes.

## 3. Generate

One `generate_image_batch` call with every prompt (hero options included), the model unset unless the user
names one. Look at all results together: same light, same palette, same level of detail. An image that
breaks the set gets one retry with a corrected prompt, only after the user says yes to its cost. If a prompt fails twice,
change the wording or the model and say so; never fall back to stock photos or a CSS gradient silently.

## 4. Save, convert and wire

1. Download each picked image (see "Getting the files into the project"). Rejected hero candidates stay in
   the scratch folder, never in the public folder.
2. Convert locally: WebP at quality about 80, the hero at most 2400 px wide plus a 1200 px version for small
   screens; section images at most twice their largest rendered width; the social image as a 1200 × 630
   JPEG. `sips` cannot write WebP: use `cwebp`, ImageMagick, Pillow or `ffmpeg`.
3. Wire them in following `references/image-wiring.md`: width and height (no layout shift), `alt` text
   that says what the image shows (empty `alt=""` for purely decorative ones), the hero loaded eagerly with
   high priority, the rest lazily, and the social image in the page's `og:image` and `twitter:image` meta
   only if the user agreed in the plan.
4. Check: every new file is used by the code, no file over about 300 KB without a reason, and the page
   still builds. Look at the page at 375 px and desktop width if a dev server is available, using real
   device emulation (browser dev tools or the DevTools protocol; a headless window resized to 375 px still
   lays out wider and gives false results), check there is no sideways scrolling, and say how you checked.

## 5. Reply

- The files written with size in pixels and KB, and the code lines changed.
- The style line, so later images can reuse it.
- The credits used (balance before and after).
- What was not checked (for example, no dev server to look at the page).

## Rules that protect the user

- Plan first, spend second: nothing generated before a yes, nothing beyond what was agreed.
- Headlines, prices and buttons stay in HTML, never baked into the image.
- No real person's likeness without permission, no other company's logo or product.
- Change only the page and the images agreed; no unrelated refactors, and no SEO tags unless agreed.
- Nothing is deployed: say the page needs the user's own build and deploy.

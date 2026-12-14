# Image wiring

How to put a generated image into each kind of project so it loads fast and does not shift the layout.
Match the project's existing pattern first: if other images already use a component or a helper, use the
same one.

## Contents

- Rules for every stack
- Next.js
- Astro
- Plain HTML and other stacks
- Social preview image

## Rules for every stack

- **Width and height** on every image, from the file's real size, so the browser reserves the space.
- **Alt text** says what the image shows in a short sentence; `alt=""` only for decoration.
- **The hero** (the largest image above the fold) loads eagerly with high priority; everything else lazily.
- **Responsive sizes:** give the browser the 1200 px and full-size versions with `srcset` and a `sizes`
  value that matches the layout (for a full-width hero, `100vw`).
- **No layout changes:** keep the existing classes, wrappers and spacing; replace the placeholder only.

## Next.js

`next/image` makes the sizes itself when the image is under `public/` or imported:

```tsx
import Image from "next/image";

<Image src="/images/hero.webp" alt="A desk with a laptop showing the sync dashboard"
  width={2400} height={1029} priority sizes="100vw" />
```

- `priority` on the hero only. With `output: "export"`, check `images.unoptimized` in `next.config`: if set,
  provide the 1200 px file yourself with a plain `<img srcset>`.
- Background-style heroes use `fill` with `className="object-cover"` inside a positioned parent.

## Astro

```astro
---
import { Image } from "astro:assets";
import hero from "../assets/hero.webp";
---
<Image src={hero} alt="..." loading="eager" fetchpriority="high" widths={[1200, 2400]} sizes="100vw" />
```

Images in `src/assets/` are optimised at build; files in `public/` are served as they are.

## Plain HTML and other stacks

```html
<img src="/images/hero.webp" srcset="/images/hero-1200.webp 1200w, /images/hero.webp 2400w"
  sizes="100vw" width="2400" height="1029" alt="..." fetchpriority="high" decoding="async">
<img src="/images/feature-sync.webp" width="1200" height="900" alt="..." loading="lazy" decoding="async">
```

A CSS background hero: set `background-image` in the existing rule and add
`<link rel="preload" as="image" href="/images/hero.webp" fetchpriority="high">` in the head.

## Social preview image

1200 × 630 JPEG, referenced with absolute URLs in the page head, only when the user agreed:

```html
<meta property="og:image" content="https://example.com/og-image.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="https://example.com/og-image.jpg">
```

In Next.js, put `og-image.jpg` next to the route as `opengraph-image.jpg`, or set `openGraph.images` in the
route's `metadata`, following whichever the project already uses.

# Icon sizes

What each platform needs from the one master icon. Every number below is from the platform's own page in
Sources, checked on 2026-12-11. Where a page gives no number, this file says so instead of guessing.

## Contents

- iOS, iPadOS and macOS
- Android launcher icon
- Google Play listing icon
- Web: favicon and Apple touch icon
- Web: PWA manifest icons
- Sources

## iOS, iPadOS and macOS

- **One 1024 × 1024 px square image.** The system scales it down for Settings, notifications and other small
  places, so no other sizes are needed.
- **Square, not rounded.** The system applies the rounded-corner mask; a pre-rounded icon looks jagged.
- **Format:** a bitmap PNG, or a layered Icon Composer file. Given a PNG, the system tries to split the
  foreground from the background itself to make the dark, clear and tinted versions.
- **Background:** full-bleed and opaque. Keep the main subject centred so the mask never cuts it.
- **Colour space:** sRGB, Display P3 or Gray Gamma 2.2.
- **Appearances:** default, dark, clear and tinted. The system generates any you do not provide; make a
  dark version only if the user asks for one, and keep the same subject in every version.
- **In an Xcode project:** the file goes in `Assets.xcassets/AppIcon.appiconset/` with a `Contents.json`
  that names it. Keep the existing `Contents.json` and replace the image it points to when one exists.

## Android launcher icon

Adaptive icons (Android 8.0, API 26 and later):

- **Layers:** a foreground and a background layer, each 108 × 108 dp. Vectors are preferred, bitmaps are
  allowed.
- **Safe zone:** the inner 66 × 66 dp is never clipped by the device's mask; the outer 18 dp on each side is
  for masking and effects. The logo is at least 48 × 48 dp and at most 66 × 66 dp.
- **Monochrome layer:** optional, for themed icons from Android 13 (API 33). One flat colour on transparent.
- **No shadows or masks** around the subject's outline; the launcher adds them.
- **Declare** them in `res/mipmap-anydpi-v26/ic_launcher.xml` with `<adaptive-icon>` holding
  `<background>`, `<foreground>` and `<monochrome>`.

Pixel sizes come from the densities, which scale 3 : 4 : 6 : 8 : 12 : 16 (ldpi to xxxhdpi), with mdpi as
1×. For a bitmap layer of 108 dp that is:

| Folder | Scale | Adaptive layer (108 dp) | Legacy icon (48 dp) |
|---|---|---|---|
| `mipmap-mdpi` | 1× | 108 px | 48 px |
| `mipmap-hdpi` | 1.5× | 162 px | 72 px |
| `mipmap-xhdpi` | 2× | 216 px | 96 px |
| `mipmap-xxhdpi` | 3× | 324 px | 144 px |
| `mipmap-xxxhdpi` | 4× | 432 px | 192 px |

The legacy column is Android's own worked example for a 48 px mdpi bitmap; the adaptive column is 108 dp at
each scale. Launcher icons go in `mipmap-*` folders, not `drawable-*`.

## Google Play listing icon

- **512 × 512 px, 32-bit PNG, sRGB, at most 1024 KB.**
- **Full square.** Play applies the mask (corner radius 30% of the icon size) and the shadow; add neither.
- **Transparency:** Google's design page asks for a background with no transparency, while its upload page
  accepts "32-bit PNG (with alpha)". Make it opaque, which satisfies both.

## Web: favicon and Apple touch icon

- **Favicon:** usually 16 × 16 px, as ICO, PNG or GIF, declared with `<link rel="icon">`. MDN also advises
  PNG versions of the icon for other systems and small sizes. The pages give no fixed list of extra sizes;
  write a 32 × 32 PNG and a `favicon.ico` unless the project already uses others.
- **Apple touch icon:** a PNG named `apple-touch-icon.png` in the site root, or declared with
  `<link rel="apple-touch-icon" sizes="180x180" href="...">`. Apple's examples use 180 × 180, 167 × 167 and
  152 × 152; when the exact size is missing, iOS uses the smallest larger icon, so one 180 × 180 is enough.

## Web: PWA manifest icons

- **Sizes:** no size is mandated; the display size depends on the system. MDN's manifest example lists 72,
  128, 144, 192 and 512 px PNGs. Write 192 and 512, plus any size the project's manifest already lists.
- **Maskable icon** (`"purpose": "maskable"`): the important part stays inside a centred circle whose
  diameter is 80% of the icon (radius 40%); the outer edge may be cropped. Give it an opaque background
  that fills the whole square. Make it a separate entry: do not mark one icon `"any maskable"`.
- **The source** should be at least 1024 × 1024 px, which the master already is.

## Sources

- Apple Human Interface Guidelines, App icons:
  https://developer.apple.com/design/human-interface-guidelines/app-icons
- Android, Adaptive icons: https://developer.android.com/develop/ui/views/launch/icon_design_adaptive
- Android, Support different pixel densities: https://developer.android.com/training/multiscreen/screendensities
- Google Play icon design specifications:
  https://developer.android.com/distribute/google-play/resources/icon-design-specifications
- Google Play, Add preview assets: https://support.google.com/googleplay/android-developer/answer/9866151
- MDN, Favicon: https://developer.mozilla.org/en-US/docs/Glossary/Favicon
- MDN, Define app icons: https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/How_to/Define_app_icons
- web.dev, Maskable icons: https://web.dev/articles/maskable-icon
- Apple, Configuring web applications (Apple touch icon):
  https://developer.apple.com/library/archive/documentation/AppleApplications/Reference/SafariWebContent/ConfiguringWebApplications/ConfiguringWebApplications.html

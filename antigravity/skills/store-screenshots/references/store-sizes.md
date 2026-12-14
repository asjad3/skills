# Store screenshot sizes

The sizes and limits the App Store and Google Play accept, from their own pages in Sources, checked on
2026-12-11. Re-read the pages before a release if this date is old: both stores change these lists.

## Contents

- App Store (iPhone and iPad)
- Google Play
- Sources

## App Store (iPhone and iPad)

- **Count:** at least 1 and up to 10 screenshots per device size.
- **Format:** JPEG or PNG, with **no alpha channel or transparency**.
- **Required:** iPhone with Dynamic Island (medium display); iPad 13-inch if the app runs on iPad.
- **Scaling:** if the interface is the same across sizes, only the highest required resolution is needed;
  App Store Connect scales it down for smaller devices.

| Display | Devices (examples) | Portrait sizes (landscape is the same, flipped) | Needed |
|---|---|---|---|
| iPhone with Dynamic Island, medium | iPhone 18 Pro, 17, 16, 15 | 1179 × 2556 or 1206 × 2622 | Required |
| iPhone with Dynamic Island, large | iPhone Air, 18 Pro Max, 17 Pro Max, 16 Plus | 1260 × 2736, 1290 × 2796 or 1320 × 2868 | Optional |
| iPhone with Face ID, large | iPhone 14 Plus, 13 Pro Max, 11 | 1284 × 2778 or 1242 × 2688 | Only if Dynamic Island large is missing |
| iPhone with Face ID, medium | iPhone 17e, 16e, 14, 13 | 1170 × 2532, 1125 × 2436 or 1080 × 2340 | Optional |
| iPhone Duo | iPhone Duo | outer 1398 × 2034, inner 2007 × 2853 | Required from April 2027 for apps built with the iOS 27.1 SDK or later |
| iPad 13-inch | iPad Pro (M5, M4), iPad Air (M4, M3, M2) | 2064 × 2752 or 2048 × 2732 | Required if the app runs on iPad |

Default set when the user names no device: **1206 × 2622** for iPhone and **2064 × 2752** for iPad, in
portrait. Older and smaller sizes are on the App Store Connect page.

## Google Play

- **Phone:** 2 to 8 screenshots, JPEG or 24-bit PNG with no alpha, up to 8 MB each. Each side between
  320 px and 3,840 px, and the long side at most 2.3 times the short side.
- **To be eligible for promotion:** at least 4 screenshots at 1080 px or more: 9:16 portrait of at least
  1080 × 1920, or 16:9 landscape of at least 1920 × 1080 (games: at least 3 landscape).
- **Tablets and Chromebooks:** at least 4, 16:9 or 9:16, each side 1,080 to 7,680 px.
- **Feature graphic** (required for the listing): 1024 × 500 px, JPEG or 24-bit PNG with no alpha.

Default set when the user names no device: **1080 × 1920** portrait for phones.

## Sources

- App Store Connect, Screenshot specifications:
  https://developer.apple.com/help/app-store-connect/reference/app-information/screenshot-specifications
- Google Play Console Help, Add preview assets to showcase your app:
  https://support.google.com/googleplay/android-developer/answer/9866151

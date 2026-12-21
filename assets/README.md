# Assets

Brand and demo assets for the repo. Not loaded by skills at runtime: only for the README, plugin manifests and marketplace listings.

## Files

| File | Used by | Notes |
|---|---|---|
| `logo.png` | `.codex-plugin/plugin.json` (`composerIcon`, `logo`), `.cursor-plugin/plugin.json` (`logo`) | The imagine-art GitHub organization avatar, 400×400 PNG |
| `banner.png` | GitHub social preview | 1280×640: the game-sprites knight in the forest level, with the install command |
| `demo.gif` | `README.md` top | The knight running, jumping, attacking and collecting coins in the forest level; every sprite, layer, the coin and the icon made with the game-sprites and app-icons skills. 960×540, 9.3 s, 4.4 MB |
| `examples/` | `README.md` See it work (full-size links) | One real output per developer skill (app-icons, hero-images, game-sprites, store-screenshots, video-loops, voiceover, sfx) |
| `gallery/` | `README.md` See it work | 720×405 tiles of the files in `examples/` on a dark card, so the grid lines up; the two sound tiles are waveforms drawn from the MP3s |

## Conventions

- **Logos and icons**: square PNG, 256×256 or larger.
- **Demo GIFs**: under 2 MB each, 8 to 15 seconds, looped. Exception: the README hero `demo.gif` is 4.4 MB, so its pixel art stays sharp at 960×540 (GitHub shows GIFs up to 10 MB).
- **Banner**: 1280×640, GitHub's social-preview size.

## Known gaps

- No SVG icon; the Codex `composerIcon` uses the PNG logo.

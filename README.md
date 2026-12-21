![ImagineArt Skills: make game art in Claude Code](./assets/banner.png)

# ImagineArt Skills: AI image, video, ads and music skills for Claude, Codex and Cursor

[![Install in Claude](https://img.shields.io/badge/Install_in-Claude-D97757?logo=claude&logoColor=white)](https://claude.ai/customize/plugins/new?marketplace=imagine-art%2Fskills&plugin=imagineart)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](./LICENSE)
[![Version](https://img.shields.io/badge/version-0.3.0-green.svg)](./VERSION)
[![Skills](https://img.shields.io/badge/skills-21-blueviolet.svg)](#skills)

![A pixel-art knight runs through a forest, jumps, swings his sword and collects coins. The knight, his animation frames, the forest layers, the coin and the icon were made with these skills](./assets/demo.gif)

**Make game art in Claude Code:** a character with animation frames, a parallax level, an icon and sound effects, generated in your ImagineArt account. Install, sign in with `/mcp`, then ask; the agent shows the plan and the cost first.

```
/plugin marketplace add imagine-art/skills
/plugin install imagineart@imagine-art
```

If this is useful, a star helps us a lot ⭐

AI agent skills for social content, ads, brand kits, stories, short dramas, animation, music and explainers, made with [ImagineArt](https://www.imagine.art/?ref=github-skills) (Imagine Art) through the [ImagineArt MCP](https://www.imagine.art/mcp?ref=github-skills). Works with Claude, Claude Code, Codex, Cursor and other agents that load Markdown skills.

## What is this?

ImagineArt Skills is the official skill pack for the [ImagineArt MCP](https://www.imagine.art/mcp?ref=github-skills) (`https://mcp.imagine.art`). Each skill tells your agent how to do one creative job well: plan first, show the cost, then generate images, videos, music and voice in your ImagineArt account. Nothing is posted anywhere; you get the files.

## Quickstart

1. Click **Install in Claude** above, or in Claude Code run `/plugin marketplace add imagine-art/skills` then `/plugin install imagineart@imagine-art`.
2. Sign in to ImagineArt when asked (in Claude Code, run `/mcp`).
3. Make your first render:

```
/imagineart:make-asset make a thumbnail for my video about sourdough starters
```

It picks the right model and makes the image. For batches, video or music, it tells you the credit cost first.

## Install

```
/plugin marketplace add imagine-art/skills
```

**Any AI app, one command:** `npx imagineart install` adds the ImagineArt MCP to every AI app it finds (or `brew install imagine-art/tap/imagineart`, then `imagineart install`).

```bash
npx skills add imagine-art/skills
```

**Claude (claude.ai and desktop):** click **Install in Claude** above.

**Claude Code:**

```
/plugin marketplace add imagine-art/skills
/plugin install imagineart@imagine-art
```

The plugin connects the ImagineArt MCP. Run `/mcp` and sign in to ImagineArt the first time. Without the plugin: `claude mcp add --transport http --scope user ImagineArt https://mcp.imagine.art`.

**Codex:**

```bash
codex mcp add imagineart --url https://mcp.imagine.art
npx skills add imagine-art/skills
```

**Cursor:** add the server to `~/.cursor/mcp.json`, then install the skills.

```json
{
  "mcpServers": {
    "imagineart": {
      "type": "http",
      "url": "https://mcp.imagine.art"
    }
  }
}
```

```bash
npx skills add imagine-art/skills
```

Sign in to ImagineArt when your agent first connects. More options, including the `./setup` script, in [INSTALL.md](./INSTALL.md). Agent-driven install (paste into your agent): [INSTALL_FOR_AGENTS.md](./INSTALL_FOR_AGENTS.md). End-to-end recipes: [COOKBOOK.md](./COOKBOOK.md).

## Skills

| Skill | Invoke (Claude Code) | Description |
|---|---|---|
| [`social-plan`](./skills/social-plan) | `/imagineart:social-plan` | A content plan and calendar with week 1 made in ImagineArt, or a review of what performed and a critique of a draft. |
| [`social`](./skills/social) | `/imagineart:social` | One post with caption and image, a carousel, or a reel, TikTok or Short with script, clips, music and captions. |
| [`ads-strategy`](./skills/ads-strategy) | `/imagineart:ads-strategy` | Targets from margin, budget split and tests sized before launch, or an account audit: structure, waste, tracking and what to cut. |
| [`ads-create`](./skills/ads-create) | `/imagineart:ads-create` | Ad concepts, copy and finished video and static ads, a product shot set from one photo, or which ads win and variants of the winner. |
| [`brand-kit`](./skills/brand-kit) | `/imagineart:brand-kit` | Voice, contrast-checked palette, logo and a prompt block every visual reuses. |
| [`brand-visibility`](./skills/brand-visibility) | `/imagineart:brand-visibility` | How often AI answers name you and what they cite, then the fixes: crawler access, quotable pages and off-site mentions. |
| [`make-asset`](./skills/make-asset) | `/imagineart:make-asset` | Edit, restyle or recreate a photo, edit a video, animate a photo, talking avatar, poster or book cover, product or food photo, POV walkthrough, logo, thumbnail, interior, drone, jewelry or cooking video. |
| [`story`](./skills/story) | `/imagineart:story` | A story bible and character sheets or turnarounds, scenes and episodes shot as clips with the same characters, or a picture book or comic. |
| [`short-drama`](./skills/short-drama) | `/imagineart:short-drama` | A vertical short drama series: the premise engine, cast and season arc, then each episode beat-sheeted, shot and captioned with the same cast. |
| [`animation`](./skills/animation) | `/imagineart:animation` | Animate a photo, make a motion design film for a product or brand, put a person into a reference clip, make a still speak, or reveal a logo or product. |
| [`sound`](./skills/sound) | `/imagineart:sound` | A soundtrack timed to a video, a song with lyrics, or a voiceover in a chosen voice. |
| [`explain`](./skills/explain) | `/imagineart:explain` | An infographic, a diagram, a deck's visuals, a lesson or a narrated explainer video, with exact labels and checked facts. |
| [`sabre`](./skills/sabre) | `/imagineart:sabre` | A new edit in a reference video's style, starring the user or their product. |
| [`canvas`](./skills/canvas) | `/imagineart:canvas` | Start the canvas runtime with a pickup code, read a flow page as JSON and change it with batches of node and edge operations. |
| [`app-icons`](./skills/app-icons) | `/imagineart:app-icons` | An app icon set in every size for iOS, Android, Google Play, the favicon and a PWA, saved into the project. |
| [`hero-images`](./skills/hero-images) | `/imagineart:hero-images` | A hero, section images and a social preview image for a landing page, optimised and wired into the code. |
| [`game-sprites`](./skills/game-sprites) | `/imagineart:game-sprites` | Consistent game characters, poses, animation sprite sheets, items and seamless tiles in one locked style. |
| [`store-screenshots`](./skills/store-screenshots) | `/imagineart:store-screenshots` | App Store and Play Store screenshots from the app's real screens, framed with one exact headline each. |
| [`voiceover`](./skills/voiceover) | `/imagineart:voiceover` | Voiceover from a script, one file per line, trimmed, levelled and in the project's audio format. |
| [`sfx`](./skills/sfx) | `/imagineart:sfx` | UI and game sound effects and seamless ambience loops, one clean sound per file, ready for the code. |
| [`video-loops`](./skills/video-loops) | `/imagineart:video-loops` | A short seamless background loop for a hero, encoded small for desktop and mobile with a poster. |

The skills chain: `brand-kit` writes the brand prompt block that `social`, `social-plan`, `ads-create` and `make-asset` reuse in every prompt. `story` builds the bible that `short-drama` shoots from. `sound` scores what `story`, `explain` and `social` make.

## Quick reference

| What you want | Skill |
|---|---|
| A month of posts, planned and made | `social-plan` |
| One post, carousel or reel | `social` |
| Video or static ads for a product | `ads-create` |
| Budgets, tests or an ad account audit | `ads-strategy` |
| A logo, palette and brand voice | `brand-kit` |
| To show up in ChatGPT, Perplexity and Google AI answers | `brand-visibility` |
| A quick edit, thumbnail, poster, product photo or talking avatar | `make-asset` |
| A film, storyboard or picture book with consistent characters | `story` |
| A vertical short drama series | `short-drama` |
| A photo brought to life, or a logo reveal | `animation` |
| Music, a song or a voiceover | `sound` |
| An infographic, diagram, deck visuals or explainer video | `explain` |
| A trending edit remade with you in it | `sabre` |
| An agent working on your ImagineArt flow canvas | `canvas` |
| An app icon, favicon or PWA icons | `app-icons` |
| Images for a landing page, wired into the code | `hero-images` |
| Game sprites, sprite sheets or tiles | `game-sprites` |
| App Store or Play Store screenshots | `store-screenshots` |
| Voice lines or narration saved into an app or game | `voiceover` |
| Sound effects or an ambience loop | `sfx` |
| A seamless background video for a hero | `video-loops` |

## Examples

One real run of each developer skill, made with the ImagineArt MCP on a test project and finished on the machine as the skill describes.

| Skill | Result |
|---|---|
| `app-icons` | ![Launcher icon in a round mask, themed monochrome layer, 16 and 32 px checks and the maskable PWA icon](./assets/examples/app-icons.png) |
| `hero-images` | ![Landing page hero: a sunlit desk by a window with a mug, a plant and a notebook](./assets/examples/hero-images.webp) |
| `game-sprites` | ![Pixel art knight sprites, front, side and back, keyed onto transparency](./assets/examples/game-sprites.png) |
| `store-screenshots` | ![App Store and Play Store screenshots with the headline "Track every habit"](./assets/examples/store-screenshots.jpg) The app screen is a mock drawn for the test; the background is generated. |
| `video-loops` | ![Seamless background loop: curtains moving in the breeze](./assets/examples/video-loops.gif) |
| `voiceover` | [voiceover-welcome.mp3](./assets/examples/voiceover-welcome.mp3): "Welcome back. Your streak is safe for today." Normalised to -16 LUFS. |
| `sfx` | [sfx-ui-tap.mp3](./assets/examples/sfx-ui-tap.mp3): a soft UI tap, start trimmed, peak at -6 dBFS. |

## Same prompt, 4 models

<p align="center"><img src="https://raw.githubusercontent.com/imagine-art/magi-2-api/main/assets/compare.gif" width="800" alt="One paper boat prompt and start frame run on Magi 2, Kling 4, Seedance 2.5 and MiniMax H3"></p>

One start frame and one prompt, 5 seconds on each of four video models, all with sound. Ask for any of them by name, for example "make a 5 second Kling 4 clip from this image".

| Model | Repo: example clips, exact prompts, price table, code |
|---|---|
| Magi 2 | [imagine-art/magi-2-api](https://github.com/imagine-art/magi-2-api) |
| Kling 4 | [imagine-art/kling-4-api](https://github.com/imagine-art/kling-4-api) |
| Seedance 2.5 | [imagine-art/seedance-2.5-api](https://github.com/imagine-art/seedance-2.5-api) |
| MiniMax H3 | [imagine-art/minimax-h3-api](https://github.com/imagine-art/minimax-h3-api) |

## Related projects

- [ImagineArt CLI](https://github.com/imagine-art/cli): generate from your terminal and connect the MCP to your AI apps with `npx imagineart`
- [ImagineArt JavaScript SDK](https://github.com/imagine-art/imagine-js): call the ImagineArt API from your own app
- [ImagineArt MCP](https://www.imagine.art/mcp?ref=github-skills)

## License

MIT, see [LICENSE](./LICENSE).

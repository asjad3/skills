<div align="center">

# ImagineArt Skills: AI image, video, ads and music skills for Claude, Codex and Cursor

<img src="./assets/demo.gif" width="100%" alt="A pixel-art knight runs through a forest, jumps, swings his sword and collects coins. The knight, his animation frames, the forest layers, the coin and the icon were made with these skills">

</div>

```
/plugin marketplace add imagine-art/skills
/plugin install imagineart@imagine-art
```

<p align="center">Game art, ads, social posts, stories, music and voice, made in your ImagineArt account from Claude Code, Cursor or Codex. Sign in with <code>/mcp</code>, then ask: the agent shows the plan and the cost before it makes anything.</p>

<p align="center">
  <a href="https://claude.ai/customize/plugins/new?marketplace=imagine-art%2Fskills&plugin=imagineart"><img src="https://img.shields.io/badge/Install_in-Claude-D97757?logo=claude&logoColor=white" alt="Install in Claude"></a>
  <a href="./LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue.svg" alt="License: MIT"></a>
  <a href="./VERSION"><img src="https://img.shields.io/badge/version-0.3.0-green.svg" alt="Version 0.3.0"></a>
  <a href="#skills"><img src="https://img.shields.io/badge/skills-21-blueviolet.svg" alt="21 skills"></a>
</p>

## What is this?

The official skill pack for the [ImagineArt MCP](https://www.imagine.art/mcp?ref=github-skills) (`https://mcp.imagine.art`). Each skill teaches your agent one creative job: plan first, show the cost, then generate images, video, music and voice with [ImagineArt](https://www.imagine.art/?ref=github-skills). Nothing is posted anywhere; you get the files.

## See it work

One real run of each developer skill, on a test project for a habit tracker app: the skill, then what you'd type. Click a picture for the full-size file.

<table>
  <tr>
    <td colspan="2" align="center">
      <a href="./assets/examples/hero-images.webp"><img src="./assets/examples/hero-images.webp" width="100%" alt="Landing page hero: a sunlit desk by a window with a mug, a plant and a notebook"></a><br>
      <b>hero-images</b><br>“make a hero image for my landing page”
    </td>
  </tr>
  <tr>
    <td width="50%" align="center">
      <a href="./assets/examples/app-icons.png"><img src="./assets/gallery/app-icons.webp" width="100%" alt="Launcher icon in a round mask, themed monochrome layer, 16 and 32 px checks and the maskable PWA icon"></a><br>
      <b>app-icons</b><br>“make an app icon for my habit tracker”
    </td>
    <td width="50%" align="center">
      <a href="./assets/examples/game-sprites.png"><img src="./assets/gallery/game-sprites.webp" width="100%" alt="Pixel art knight sprites, front, side and back, keyed onto transparency"></a><br>
      <b>game-sprites</b><br>“make a pixel-art knight for my platformer”
    </td>
  </tr>
  <tr>
    <td width="50%" align="center">
      <a href="./assets/examples/store-screenshots.jpg"><img src="./assets/gallery/store-screenshots.webp" width="100%" alt="App Store and Play Store screenshots with the headline Track every habit"></a><br>
      <b>store-screenshots</b><br>“make App Store screenshots from my app's screens”
    </td>
    <td width="50%" align="center">
      <a href="./assets/examples/video-loops.gif"><img src="./assets/examples/video-loops.gif" width="100%" alt="Seamless background loop: curtains moving in the breeze"></a><br>
      <b>video-loops</b><br>“make a calm background loop for my hero”
    </td>
  </tr>
  <tr>
    <td width="50%" align="center">
      <a href="./assets/examples/voiceover-welcome.mp3"><img src="./assets/gallery/voiceover.webp" width="100%" alt="Waveform of the voiceover line: Welcome back. Your streak is safe for today."></a><br>
      <b>voiceover</b><br>“read my welcome line as a voiceover”
    </td>
    <td width="50%" align="center">
      <a href="./assets/examples/sfx-ui-tap.mp3"><img src="./assets/gallery/sfx.webp" width="100%" alt="Waveform of a soft UI tap sound"></a><br>
      <b>sfx</b><br>“make a soft tap sound for my buttons”
    </td>
  </tr>
</table>

The app screen in the store screenshots is a mock drawn for the test; the background is generated. The two sounds open as MP3 files.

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

## Install

**Claude Code**

```
/plugin marketplace add imagine-art/skills
/plugin install imagineart@imagine-art
```

Run `/mcp` and sign in to ImagineArt the first time, then try:

```
/imagineart:make-asset make a thumbnail for my video about sourdough starters
```

It picks the right model and makes the image. For batches, video or music, it tells you the credit cost first.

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

**Codex**

```bash
codex mcp add imagineart --url https://mcp.imagine.art
npx skills add imagine-art/skills
```

**Anything else:** `npx imagineart install` adds the ImagineArt MCP to every AI app it finds; on claude.ai and the Claude desktop app, use **Install in Claude** above. More options, including the `./setup` script, are in [INSTALL.md](./INSTALL.md); [INSTALL_FOR_AGENTS.md](./INSTALL_FOR_AGENTS.md) is a runbook to paste into your agent, and [COOKBOOK.md](./COOKBOOK.md) has end-to-end recipes.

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

- [ImagineArt CLI](https://github.com/imagine-art/cli): `npx imagineart` makes images, video and music from your terminal and connects the ImagineArt MCP to your AI apps.
- [ImagineArt JavaScript SDK](https://github.com/imagine-art/imagine-js): `npm i @imagineartofficial/sdk` calls the ImagineArt API from your own app or server.
- [ImagineArt MCP](https://www.imagine.art/mcp?ref=github-skills): the server these skills run on, for any MCP client.

If this is useful, a star helps us a lot ⭐

## License

MIT, see [LICENSE](./LICENSE).

# Install ImagineArt Skills

These skills ship in this repo:

- **`social-plan`**: a content plan and calendar with week 1 made in ImagineArt, or a review of what performed
- **`social`**: one post, carousel, reel, TikTok or Short
- **`ads-strategy`**: targets, budget split and tests from real margins, or an ad account audit
- **`ads-create`**: ad concepts, copy, video and static ads, product shot sets and variants of winners
- **`brand-kit`**: voice, contrast-checked palette, logo and a reusable brand prompt block
- **`brand-visibility`**: how AI answers mention the brand, then crawler, page and off-site fixes
- **`make-asset`**: one finished asset or edit on a proven recipe (photo edit, thumbnail, logo, talking avatar and more)
- **`story`**: story bibles, character sheets, storyboards shot as clips, picture books
- **`short-drama`**: vertical short drama series with a consistent cast
- **`animation`**: living portraits, motion design films, person-in-a-clip, reveals
- **`sound`**: scores, songs and voiceovers
- **`explain`**: infographics, diagrams, slide visuals, lessons and explainer videos
- **`sabre`**: a reference edit remixed with the user as the star
- **`canvas`**: an agent working on an ImagineArt flow canvas page
- **`app-icons`**: an app icon set in every size for iOS, Android, Google Play, the favicon and a PWA
- **`hero-images`**: landing page hero, section and social preview images, wired into the code
- **`game-sprites`**: consistent game characters, sprite sheets, items and seamless tiles
- **`store-screenshots`**: App Store and Play Store screenshots from the app's real screens
- **`voiceover`**: voiceover from a script, one file per line
- **`sfx`**: UI and game sound effects and ambience loops
- **`video-loops`**: seamless background video loops with a poster

They chain: `brand-kit` writes the brand prompt block the social, ads and make skills reuse. `story` builds the bible `short-drama` shoots from. `sound` scores what `story`, `explain` and `social` make.

## Prerequisites

The skills drive the [ImagineArt MCP](https://www.imagine.art/mcp?ref=github-skills) at `https://mcp.imagine.art`. Connect it in your agent and sign in to ImagineArt:

| Agent | Command |
|---|---|
| Claude Code | `claude mcp add --transport http imagineart https://mcp.imagine.art`, then `/mcp` to sign in (the plugin in Option 3 does this for you) |
| Codex | `codex mcp add imagineart --url https://mcp.imagine.art` |
| Cursor | add `"imagineart": { "type": "http", "url": "https://mcp.imagine.art" }` under `mcpServers` in `~/.cursor/mcp.json` |

`voiceover`, `sfx` and `video-loops` need `ffmpeg` and `ffprobe` installed. `sabre` also uses `ffmpeg` locally when it can, and `canvas` needs Node 22 or newer.

## Option 1: `npx skills` (recommended, cross-agent)

Works with Claude Code, Cursor, Codex and any agent that picks up `~/.<agent>/skills/<name>/SKILL.md`. Requires Node.js.

```bash
npx skills add imagine-art/skills
```

Installs all 21 skills. The `skills` CLI detects the host agent and writes each skill to the right path.

## Option 2: Install in Claude

For claude.ai and the Claude desktop app, open [Install in Claude](https://claude.ai/customize/plugins/new?marketplace=imagine-art%2Fskills&plugin=imagineart). It adds the plugin, including the MCP connection.

## Option 3: Claude Code marketplace

Claude Code only. Inside Claude Code:

```
/plugin marketplace add imagine-art/skills
/plugin install imagineart@imagine-art
```

Pulls the plugin manifest from `.claude-plugin/marketplace.json`, registers all 21 skills (`/imagineart:social-plan`, `/imagineart:make-asset`, ...) and connects the MCP from `.mcp.json`.

## Option 4: Setup script

Universal fallback. Clones the repo locally and symlinks each skill into the agent's expected directory.

```bash
git clone --depth 1 https://github.com/imagine-art/skills.git
cd skills
./setup
```

The script detects Claude Code, Cursor or Codex (override with `--host <agent>`), symlinks each skill into place and prints how to connect the MCP. Idempotent.

On Windows (Git Bash), symlinks need Developer Mode. Without it, the script copies each skill instead, and running `./setup` again after `git pull` replaces the copies with the new version.

## Verify

In your agent, ask:

> "What's my ImagineArt credit balance?"

The agent should call the ImagineArt `get_balance` tool, which spends no credits, and report the balance.

## Updating

| Method | Update command |
|---|---|
| `npx skills` | re-run `npx skills add imagine-art/skills` |
| Claude Code marketplace | `/plugin update imagineart@imagine-art` |
| Setup script | `cd skills && git pull && ./setup` |

For a custom skills directory, run `./setup --host codex --target-dir <directory>`. The default Codex destination is `~/.agents/skills`.

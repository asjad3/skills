---
version: 0.3.0
name: game-sprites
description: |
  Make game art with ImagineArt that stays consistent: a character sheet first, then poses, animation frames packed into sprite sheets, items and seamless tiles, all in one locked style and saved into the game project with engine-ready names. Use when: "sprites for my game", "character sprite sheet", "walk cycle", "idle animation", "tileset", "seamless texture", "game items". NOT for: a film or comic with recurring characters (use story), an app icon (use app-icons), game sound (use sfx or voiceover). Skills named here that are not installed are not part of this plugin: say so instead of calling them.
---

# Game sprites

Game art that looks like one game: a locked style, an approved character sheet, then every pose, frame and
tile made from it with ImagineArt and assembled on this machine. Follow `references/imagineart-tools.md`
for every hand-off; frame counts, sheet layout and fixes are in `references/sprite-pipeline.md`.

## Before anything: the ImagineArt tools

If `generate_image` is not available in this conversation, tell the user to connect ImagineArt: sign in to the ImagineArt plugin's connection (in Antigravity, `/plugin`, expand imagineart, Sign in; in Claude Code, `/mcp`), or install the ImagineArt plugin from their agent's marketplace, then stop.

## Pick the job from the request

| The user wants | Job |
|---|---|
| A new character, or a character's poses | Character: sheet, then poses |
| A walk, run, idle or attack animation | Animation: from the approved sheet |
| Ground, wall or terrain tiles, or a seamless texture | Tiles |
| Pickups, weapons, props, UI items | Items: one batch on the same style |

## 1. Read the project, then ask only what is missing

Look before asking: the engine (Godot `project.godot`, Unity `Assets/`, Phaser or a web canvas, Pygame), the
art folder and its naming, the tile or sprite size already used (16, 32, 64 px), pixel art or not, the
camera view (side-on, top-down, isometric). An existing sprite is the style reference: note its path, and propose uploading it in the plan.

Ask once for what is still unknown: the character or item in a sentence, the style if no art exists, and
the actions needed (default for a character: idle and walk).

## 2. Lock the style

Write one style paragraph of 60 to 90 words: medium (pixel art, hand-painted, flat vector), outline, light
direction, palette by role with hex values (the hero contrasts with the ground), the camera view, and a
flat background key colour that does not appear in the character (default magenta #FF00FF; green #00FF00
for pink or purple characters). The user approves it once. It is pasted byte for byte into every prompt
for the rest of the job; never reword it.

## 3. Show the plan and the cost, then wait

- The style paragraph, the job, and the list of assets with file names.
- The upload, if an existing sprite is the reference: its exact path, sent to the chosen organization.
- The generations: the sheet (2 options as one `generate_image_batch` with 2 prompts, 2 images), then the poses or items as one
  `generate_image_batch` with the approved sheet as `image_url`; an animation as one `generate_video` clip
  per action from a key pose; tiles as one image each.
- The cost: the number of images and seconds of video, and the balance from `get_balance`.

Ask before each stage: the sheet first, then "Make the N poses now?". Generate nothing before a yes.

## 4. Make it

- **Character sheet:** front, side and back of the character on the key colour, full body, same scale, in
  the style paragraph. The picked sheet is the reference for everything after it.
- **Poses and items:** `generate_image_batch`, one prompt per pose or item, each with the style paragraph,
  the sheet as `image_url`, "single character, full body, centred, on a flat #FF00FF background, no shadow,
  no ground, no text".
- **Animation:** a key pose image, then `generate_video` with it as the one `image_url`, and the motion in
  the prompt plus "camera locked, character stays in place, facing right, no other action, no new objects".
  Extract frames with `ffmpeg` and pick them evenly, as in `references/sprite-pipeline.md`.
- **Tiles:** a top-down square of the surface, "seamless, tileable, even lighting, no shadows, no
  vignette"; check the seam locally and fix it there.

## 5. Assemble on this machine

Follow `references/sprite-pipeline.md`: key out the background colour locally (no extra generations),
trim every frame to the same box, anchor it bottom-centre, scale down (nearest-neighbour for pixel art),
pack frames into a grid sheet, and write the metadata the engine needs. File names carry the facts:
`knight_walk_8f_64x64.png`.

## 6. Reply

- The files written: each sheet with frame count, cell size and fps, plus loose sprites and tiles.
- The style paragraph, so later assets match.
- The credits used (balance before and after), and one line on anything that needs a fix by hand.

## Rules that protect the user

- Plan first, spend second, one stage at a time: nothing generated before a yes.
- The approved sheet and style paragraph are never redesigned unless the user asks.
- No characters, logos or art from existing games or franchises, even renamed.
- A size, name, folder or frame count the user gives wins over this skill's defaults.

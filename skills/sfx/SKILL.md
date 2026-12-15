---
version: 0.3.0
name: sfx
description: |
  Make sound effects for an app or game with ImagineArt: UI clicks, alerts, pickups, hits, footsteps and seamless ambience loops, one clean sound per file, trimmed, levelled and converted to the project's format with names the code can use. Use when: "sound effects for my game", "button click sound", "notification sound", "ambience loop", "footsteps", "UI sounds". NOT for: music or a soundtrack (use sound), voice lines (use voiceover), a sound mixed into a video (use sound or sabre). Skills named here that are not installed are not part of this plugin: say so instead of calling them.
---

# Sound effects

One clean sound per file, made with ImagineArt and finished on this machine so the project can play it.
Follow `references/imagineart-tools.md` for every hand-off; formats, levels and the `ffmpeg` commands are in
`references/audio-formats.md`.

## Before anything: the ImagineArt tools

If `generate_sound_effect` is not available in this conversation, tell the user to connect ImagineArt: sign in to the ImagineArt plugin's connection (in Antigravity, `/plugin`, expand imagineart, Sign in; in Claude Code, `/mcp`), or install the ImagineArt plugin from their agent's marketplace, then stop.

## 1. Read the project, then ask only what is missing

Look before asking: the engine or platform, the audio folder, existing sounds (`ffprobe` one for format
and length), and where sounds would be triggered in the code (buttons, collisions, notifications). Check
that `ffmpeg` and `ffprobe` are installed before anything is generated.

Ask once for what is still unknown: the list of sounds, and the feel in a few words (retro 8-bit,
realistic, soft and minimal). If the user gives no list, propose one from the code, smallest first: a small
game needs about 5 (main action, feedback, reward, failure, one ambience); an app about 3 (tap, success,
error).

## 2. Show the plan and the cost, then wait

One row per sound:

| File | Prompt | Length | Loop |
|---|---|---|---|
| `ui_tap_01.ogg` | soft short click, like a light switch, close and dry | 0.5 s | no |
| `amb_forest_loop.ogg` | gentle forest ambience, birds far away, light wind | 15 s | yes |

- Prompts describe one sound only, with "no music, no voice" for isolation.
- Lengths from 0.5 to 22 seconds; UI sounds as short as allowed, ambience 10 to 20 seconds with `loop`.
- The format and levels from `references/audio-formats.md`.
- The cost: the number of sound generations, and the balance from `get_balance`.

Ask: "Make these N sounds now?" Generate nothing before a yes.

## 3. Generate

One `generate_sound_effect` call per row with its `prompt`, `duration` and `loop`, and the chosen `org_id`. Save each
result (see "Getting the files into the project"). A sound that comes out wrong (music in it, the wrong
thing) gets one retry with a sharper prompt, only after the user says yes to its cost.

## 4. Process and save

Following `references/audio-formats.md`:

- **One-shots:** level first (generated sounds can be very quiet), trim silence at the start only (sounds
  must fire instantly), fade the tail instead of cutting it, balance them against each other, convert.
- **Loops:** keep the full length (no trimming), check the join by concatenating the file to itself and
  measuring for a jump at the seam; convert without fades.

Write them where the project keeps audio. Wire them into the code only if the plan said so, using the
project's existing audio helper, and start sound only after a user tap or click (browsers block autoplay);
the app must still work with sound off.

## 5. Check and reply

`ffprobe` each file and measure its level. Then reply with the files written (length, loop or not), the
credits used (balance before and after), and "Checked by measurement only: listen on phone speakers
before shipping".

## Rules that protect the user

- No sounds copied from or imitating a known game, film or brand (a famous jingle or a console start-up
  sound).
- Plan first, spend second: nothing generated before a yes, nothing beyond what was agreed.
- A format, name, folder or length the user gives wins over this skill's defaults.

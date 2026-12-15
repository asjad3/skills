---
version: 0.3.0
name: voiceover
description: |
  Make voiceover from a script with ImagineArt and save it into the project in the format it uses: narration for an app, game or web page, one file per game or UI line, trimmed, loudness-normalised and named so the code can find it. Use when: "voiceover for my app", "record these lines", "voice lines for my game", "narration file", "text to speech for onboarding". NOT for: a soundtrack or song (use sound), a talking avatar video (use make-asset), a narrated explainer video (use explain), sound effects (use sfx). Skills named here that are not installed are not part of this plugin: say so instead of calling them.
---

# Voiceover

Voice from the user's script, made with ImagineArt, then trimmed, normalised and converted on this machine
into the files the project plays. Follow `references/imagineart-tools.md` for every hand-off; formats,
loudness targets and the `ffmpeg` commands are in `references/audio-formats.md`.

## Before anything: the ImagineArt tools

If `generate_speech` is not available in this conversation, tell the user to connect ImagineArt: sign in to the ImagineArt plugin's connection (in Antigravity, `/plugin`, expand imagineart, Sign in; in Claude Code, `/mcp`), or install the ImagineArt plugin from their agent's marketplace, then stop.

## Pick the job from the request

| The user wants | Job |
|---|---|
| One narration: onboarding, a trailer, a page | Narration: one file, or one per paragraph if the code plays them apart |
| Many short lines for a game or UI | Lines: one file per line, each with an id |

## 1. Read the project, then ask only what is missing

Look before asking: where audio lives and its format (`ffprobe` an existing file), the engine or platform,
any line list in the repo (a JSON or CSV of dialogue, localisation files). Check that `ffmpeg` and
`ffprobe` are installed before anything is generated; if not, say which to install and stop.

Ask once for what is still unknown:

- **The script**, word for word. If you shorten or rewrite it, show the change and offer the user's
  original exactly.
- **The voice:** call `list_options` with kind `voice` and share the preview links so the user picks. Never
  invent a voice name or id. One voice per character, kept for every line.
- **The language and pace**, if not clear.

## 2. Show the plan and the cost, then wait

- The script as it will be read, split into files, each with its file name: `vo_onboarding_01.mp3`, or for
  lines the id from the project (`npc_guard_greet_01.ogg`).
- The voice, speed (0.7 to 1.2, default 1) and any delivery tags (`[calm]`, `[excited]`) only where the
  user asked for emotion.
- **Timing:** about 150 words a minute at speed 1. If a line must fit a slot (an animation, a video), give
  its estimated length and the slot.
- The format and loudness from `references/audio-formats.md`.
- The cost: the number of speech generations and the total characters, and the balance from `get_balance`.

Ask: "Record these N files now?" Generate nothing before a yes.

## 3. Record

One `generate_speech` call per file (up to 5000 characters each; split longer narration at paragraph
breaks), the agreed `voice` or `voice_id`, `speed` and settings, and the chosen `org_id`. Save each result (see
"Getting the files into the project").

A take that is too long for its slot is re-recorded with a tighter script or a slightly higher `speed`
(one retry, only after the user says yes to its cost); never speed up or stretch the audio file afterwards.

## 4. Process and save

For each file, following `references/audio-formats.md`: normalise to the target (default -16 LUFS, -1 dBTP)
first, then trim leading and trailing silence, and convert to the project's format and sample rate. Write
the files where the project keeps audio, and update the line list or manifest only if the plan said so.

## 5. Check and reply

`ffprobe` each file (codec, sample rate, channels, duration) and measure its loudness. Then reply with:

- the files written, each with its duration;
- the voice and settings used, so later lines match;
- the credits used (balance before and after);
- "Checked by measurement only: listen before shipping", since you cannot hear the result.

## Rules that protect the user

- Never clone or imitate a real person's voice unless the user owns the cloned voice or has that person's
  permission. Stock voices from `list_options` are fine.
- The script is the user's: no added claims, no rewrites without showing them.
- Plan first, spend second: nothing recorded before a yes, nothing beyond what was agreed.
- A format, name, folder or voice the user gives wins over this skill's defaults.

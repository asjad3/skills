---
version: 0.3.0
name: sound
description: |
  Make the sound with ImagineArt: a score timed to a video or scene list, a song with lyrics, or a voiceover in a chosen voice. Use when: "soundtrack for this video", "background music", "jingle", "song with lyrics", "voiceover", "narration". NOT for: a person on screen saying the words (use make-asset), a narrated explainer (use explain), voice lines saved into an app or game project (use voiceover), or sound effects (use sfx).
---

# Sound: score, song or voiceover

Make the sound for a piece of work with ImagineArt: music timed to a picture, a song with lyrics, or a
voiceover in a chosen voice. Pick the mode from the request, load its file with `get_skill_file`, and follow
its steps.

## Pick the mode from the request

| The user wants | Mode | Load |
|---|---|---|
| A soundtrack, score or background music for a video or scene list; music that hits the cuts; a sting, sound logo, intro, outro or loop | Score | `references/sound-score.md` |
| A song with lyrics: a jingle, a brand anthem, a birthday or kids' song, a track for a reel | Song | `references/sound-song.md` |
| A voiceover or narration: a script tightened to a slot, a voice chosen by ear, the read, then the mix under music and video | Voiceover | `references/sound-voiceover.md` |

Instrumental music with no picture to follow is Score with a one-row cue sheet. A video that needs both voice
and music runs Voiceover first (the read sets the timings), then Score, and mixes as Voiceover's last step says.

Not this skill: a person on screen saying the words (`make-asset`, Talking avatar recipe), a narrated
explainer planned scene by scene (`explain`), a single sound effect (`generate_sound_effect` directly).

## What every mode shares

Read `references/sound-briefs.md` (music prompts, cue sheets, vocals and lyrics, voice direction, reading rates,
loudness) before writing a prompt or timing a script, and follow `references/imagineart-tools.md` for every
generation: show the plan and the count, generate after the yes.

## Rules that protect the user (every mode)

- **No imitation** of a named living artist, a real song, a recognisable score or a real person's voice.
- **Music rights**: commercial use follows ImagineArt's terms for the user's plan; say so before a paid ad,
  release or broadcast, which are business uses.
- **Disclose** AI-generated music, vocals and voices where the platform or the law requires it (ads,
  political content, some markets).
- **Spend only what was agreed**: every cue, take, variation and chunk is one generation, made only after a
  yes; never add seconds, takes or voices unasked.
- **Nothing is published.** The tracks and reads are files; the user places and posts them.

Each mode's file adds the rules specific to it.

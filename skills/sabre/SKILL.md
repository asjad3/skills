---
version: 0.3.0
name: sabre
description: |
  Remix a reference video edit with the user or their product as the star: read the reference's cuts, beats, effects and text, plan matching scenes, make them with ImagineArt and cut a finished video on the beat. Use when: "remix this video with me", "make this edit about my brand", "same style as this reel", "recreate this trend". NOT for: a reel from scratch (use social), or animating one photo (use animation).
---

# Sabre: remix a reference edit

Turn a reference video (a viral edit, a trend, a launch reel) into a new edit in the same style, starring the
user or their product. Sabre studies how the reference moves (its cuts, beats, flashes, camera moves, text
and colour), plans new scenes for the user's subject, generates them with ImagineArt, and cuts them into a
finished video on the beat.

You do the analysis and the editing in your own code environment; ImagineArt makes the images and the video
clips. Follow the hand-off rules in `references/imagineart-tools.md`.

Load each reference file when its step starts, not before:

- `references/sabre-analysis.md` for Step 2
- `references/sabre-generation.md` for Steps 4 and 5
- `references/sabre-edit.md` for Step 6

## What Sabre makes

The result follows the reference closely: the same number of shots in the same order, each with the same
length, framing, angle, camera move, action beat, transition, text treatment and grade. What changes is the
subject (the user), the places and props (the user's theme), and the words. Someone who knows the reference
should recognise its edit within a second. Never reuse its footage or audio unless the user owns it.

The usual failure is a remix that only borrows the mood: a few generated clips left to run at their own pace,
cut loosely and captioned at the end. Avoid it: every reference cut is a cut in the remix, landing on the
reference's own timing, with the text animated the way the reference animates it. Where those cuts come from
is an editing question, not a generation one, and one long take can supply several of them.

## Step 1: intake

Gather what you need from the message and attachments before asking anything:

- **The reference video.** Attached, or a file in your environment. A link to a public post can only be used
  if you can download it in your environment and the user has the right to use it; otherwise ask them to
  attach the file.
- **The subject.** The user's photo (the person who stars in it) or a product photo. Only the user, or someone
  who gave permission, never a minor. Photos go through `request_image_upload` so they have ImagineArt links.
- **The brief, if any.** "Make it about my coffee brand", a topic, words that must appear, a song to keep.
  A reference plus a subject photo with no other text is already a complete request.
- **Format.** Default to the reference's aspect ratio and a length close to it (most edits are 10 to 30
  seconds).

Ask at most one short question, and only for something you cannot infer: usually a missing subject photo.

**Check your environment first**, and check both halves of it. Run `ffmpeg -version` and `ffprobe -version`,
installing them if they are missing. Then check you can actually reach the file, with `curl -sI` on the
reference's URL. The second check fails more often than the first: many sandboxes run code but have no
network, and a URL you cannot open is the same as no reference at all.

- **Tools and network both work.** Measure and cut the video yourself, as the rest of this skill describes.
  This is the best result: you can look at as many frames as you like.
- **Network blocked.** Read the reference with `inspect_video` instead, which measures it on the server and
  hands back the timing and contact sheets of its frames. Plan and generate as normal. Step 6 then cuts the
  edit on the server with `render_edit`, because the generated clips cannot be downloaded either.
- **No code at all.** Say so in one line, read the reference with `inspect_video`, and cut it with `render_edit`.

`inspect_video` only reads video that is already in the user's ImagineArt library. You cannot put it there
yourself: the upload tools take images, and a file attached to this chat never reaches the server. So when
the reference is an attachment or an outside link and you cannot download it either, ask the user to add it
to ImagineArt and say why, or fall back to the plan-only version (Step 3 and copy-ready prompts).

## Step 2: read the reference

Follow `references/sabre-analysis.md`. You measure the timing with ffmpeg (cuts, beats, flashes, motion) and
look at the frames yourself on contact sheets. Inspect the whole video, start to end, not a few keyframes.
When you cannot download the file, `inspect_video` returns the same measurements and sheets from the server;
the reference file's "Reading it with inspect_video" section says how to work from those.

The output of this step is a **beat sheet**: one row per cut of the reference, with its time range, what is
on screen, the camera move, effects, text, and the audio event it lands on. Keep it as a file in your working
directory; show the user a short summary (length, number of cuts, cut rate, the signature moves) rather than
the whole table.

## Step 3: plan the remix

Write the plan before generating anything:

1. **Concept.** One or two sentences: what the new edit is about and why it ends where it does.
2. **Shot list.** One row per reference shot, in the same order and with the same time range: the
   reference's framing, angle, camera move and action beat, restaged with the user's subject in the user's
   theme, plus the words on screen and when each appears. Merge two reference shots into one only when one is
   under half a second, and say so: that drops a cut from the remix, which is a different thing from covering
   two shots with one take.
3. **Energy map.** Where the cuts, flashes, shakes, zoom punches and speed ramps land on the output timeline,
   taken from the reference's rates (if the reference cuts every 0.4 s in the drop, so does the remix).
4. **Assets to make.** Stills (one plate per location, one first frame per take) and one video take per
   setup, each with model, duration, resolution and aspect ratio, and which shots it covers. Group the shot
   list into setups first, following "Takes and setups" in `references/sabre-generation.md`.
5. **Sound.** The user's own track, an ImagineArt track from `generate_music`, or the reference's audio only
   if the user has the right to use it. Sound effects from `generate_sound_effect`.
6. **Cost.** How many images and takes, their lengths, how many shots each take covers, and the model and
   resolution each is generated at. Call `get_balance` if the run is large.

Show the concept, the shot list (short form) and the asset count, then go straight on to the moodboard: stills
cost little, and the board is where the user approves the look.

## Step 4: moodboard

Make the stills first and get the look approved before any video is generated. Videos are the expensive part;
a wrong look caught here costs a few images instead of a dozen clips.

Follow `references/sabre-generation.md` for the hero anchor and location plates. Then present the board: the
hero still, each location plate, two or three reference frames they answer to, the palette and the text style.

- In Claude Design or any client that can show a canvas or page, lay the board out as one page: reference
  frames on the left, the matching new stills on the right, palette swatches and a type sample below.
- Elsewhere, the image cards that `generate_image` shows are the board; add one line per still saying which
  shot it serves.

Ask "Generate the clips?" and apply notes ("warmer", "less busy", "different street") by regenerating only
the stills they touch.

## Step 5: generate the clips

Follow `references/sabre-generation.md`: every take in one `generate_video_batch` call at 1080p, with the
reference's own span for that setup as motion reference where your environment can upload it. Check each clip's
frames as it lands, before choosing in and out points, and retake only the ones that fail.

## Step 6: cut the edit

Follow `references/sabre-edit.md`. Download the clips into your environment, cut them to the beat sheet's
timing, add the planned effects, text and sound, render, and check the whole output against the plan before
showing it.

## Step 7: deliver

- The finished video file, offered for download from your environment, plus a small preview if the file is
  large.
- One short paragraph: the concept, the run time, what was generated and how many credits it used.
- Anything that is not as planned (a shot you could not fix, a stand-in), said plainly.

The generated clips and stills are also in the user's ImagineArt library (`show_assets`). The final edit
itself stays in your environment: say so, so the user downloads it.

Then call `sabre` with `delivered`, `seconds` and `shots`.

## Rules

- **Close in form, new in content.** The reference's shots, timing and text treatment; the user's subject,
  places and words. Never present generated scenes as the reference's or as real events.
- **Rights.** Use the reference only to study its style. Reuse its footage or audio only when the user says
  they own it or have permission. People in the edit are the user or people who agreed, never a minor.
- **Faces come from the models.** Never cut, warp, swap or paint a face with code. Fix a bad face by
  regenerating the still or clip.
- **Spend only what was agreed.** At most one re-roll per still and one retry per failed clip without asking.
  Never add clips, lengthen them or raise resolution unasked.
- **Keep the subject's own look.** The person wears the clothes from their own photo in every shot unless
  the user asks otherwise, and a product keeps its real shape, colour and label.

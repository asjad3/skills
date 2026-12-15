---
version: 0.3.0
name: animation
description: |
  Bring something that exists to life with ImagineArt: animate a photo into a living portrait, make a motion design film for a product, app, place or brand from one photo, put a person into a reference clip, make a still speak, or reveal a logo or product. Use when: "animate this", "make it move", "living portrait", "put me in this dance", "make them talk", "spin my logo", "product turntable". NOT for: a film, series or drama (use story or short-drama), or a reel or TikTok (use social).
---

# Animation: bring something that exists to life

Use this when the user wants movement out of something they already have - a photo, a
character, a product, a logo - rather than a video written from scratch. For a film,
series or drama load `/story`; for a reel or TikTok load `/social`.

## Pick the route first

Five routes. Read the user's own words and pick one; ask only when two genuinely fit.

| They said | Route |
| --- | --- |
| "animate this", "make it move", "living portrait", "bring it to life" | **Animate a still** |
| "my product", "my app", "my restaurant", "a brand video", "an explainer", "a billboard" | **Motion design** |
| "put me in this", "make them do this", "same dance", "like this video" | **Put a person in a clip** |
| "make them talk", "say this", "lip sync", "talking head" | **Make it speak** |
| "spin my logo", "product turntable", "3D reveal" | **Reveal** |

The two catalog routes are easy to confuse. The dividing line is the subject: **motion
design never takes a person**, and **the person presets take nothing else**.

## Animate a still

One image in, one video out: `generate_video` with that image as the single `image_url`
entry. Everything else is the prompt.

A good prompt names the movement and nothing else. The image already holds the subject,
the clothes, the lighting and the place, so describing them again fights the picture.

> `Her hair and scarf lift in a slow breeze, she blinks and the corner of her mouth rises.
> Camera holds still. Lighting unchanged.`

Rules that decide whether it reads as alive or as a warped photo:

- **One movement, plus one small second one.** Three or more and the face drifts.
- **Say what stays still**, especially the camera and the lighting. A still camera is the
  single biggest difference between a living portrait and a melting one.
- **Never introduce something the image does not contain.** No new people, no new objects,
  no change of place: the model will invent them badly.
- **4 to 6 seconds** for a portrait. Longer drifts.

## Motion design

A designed film for a thing, not a person: a product, an app, a place, a dish, an event,
a brand. One photo of the subject plus a template is the whole input.

Call `list_options` with kind `motion_design` first. It costs nothing and returns every
template with a preview video. Show the user the previews and let them pick:

> `[Product Showcase](<previewVideoUrl>)`

Then call `list_options` again with the same kind and the template's `id`. The templates
carry prompts tens of thousands of characters long, so only the picked one comes back.

That reply spells out two generations, and they run in this order:

1. **The storyboard.** `generate_image` on `gpt-image-2`, the subject's photo as
   `image_url`, the template's storyboard prompt with the user's brief appended. One image
   comes back holding a 3x3 grid of nine keyframes.
2. **The film.** `generate_video` with that grid as the only `image_url`, and the
   template's video prompt with `{aspect}` replaced by the aspect ratio the user picked.

**Ask for the aspect ratio before step 1, and make the grid in it.** The video model is
adaptive: it matches the grid's shape and ignores the `aspect_ratio` argument, so a square
grid gives a square film however the call is written. A vertical ad needs a 9:16 grid.

The grid goes into step 2 **whole**. Never cut it into nine images: the video prompt reads
the nine cells as beats of one continuous film, and separate frames break it.

Show the grid and get a yes before step 2. The grid is cheap and the film is not, and a
storyboard the user has not seen is a film generated on a guess.

These templates render no faces. If the user wants a person in it, that is a different
route.

## Put a person in a clip

The user wants themselves, or someone whose photo they have, performing something from a
reference clip - a dance, a walk, an entrance. Call `list_options` with kind
`motion_preset` first, **always**, before generating anything.

It costs nothing and returns the catalog with a thumbnail for every preset. Show the user
the thumbnails as markdown images and let them pick:

> `![Store Exit Dance](<thumbnailUrl>)`

Never pick for them when more than one fits. The movement is the whole point of the
result, and a thumbnail answers in a second what a name cannot.

Two kinds come back:

- **`motionTransfer`** - the person performs the reference's movement.
- **`objectSwap`** - the person in the reference clip is replaced by the user's person.

Once they pick, `generate_video` with the preset's `prompt`, their photo as `image_url`
and the preset's reference video as `video_url`.

If the user has their own reference clip rather than a preset, skip the catalog and pass
their clip as `video_url` the same way.

A photo of a real person needs that person's consent, and never a minor's likeness.

## Make it speak

A still plus an audio track: `generate_speech` for the voice if they have not supplied
one, then the lip-sync route in `/make-asset`, which holds the model and settings.

Load `/make-asset` for this rather than guessing settings here.

## Reveal

A logo or a single product turning, lighting sweeping across it, with no template behind
it. `generate_video` from the still, with the movement in the prompt and the subject left
alone:

> `The logo rotates slowly on its vertical axis, a highlight travelling across the metal.
> Black background, no other movement.`

Flat artwork needs the depth named ("brushed metal, bevelled edge") or it rotates as a
sheet of paper.

A reveal that wants nine designed beats rather than one turn is motion design, not this.

## Before you spend

Say the cost in credits before the first generation, and make one. Show it, then ask
before making more. A second attempt at a prompt the user has not seen is money spent on
a guess.

## When it comes back wrong

| What happened | The fix |
| --- | --- |
| The face melts or drifts | Fewer movements; name the camera as still |
| Nothing moves | The prompt described the picture, not the motion |
| New people or objects appear | Say what must not change |
| The preset ignored the subject | Wrong sub-mode: `objectSwap` replaces, `motionTransfer` drives |
| The motion design film cuts between frames | The grid was split; send it as one image |
| The film came out the wrong shape | The grid was the wrong shape; the model follows it, not the argument |
| A headline blends two panels' words | Two panels used similar type; re-run the grid, or accept it at this length |
| The product changes shape between beats | Say it is one object in every frame, and reuse the one photo |

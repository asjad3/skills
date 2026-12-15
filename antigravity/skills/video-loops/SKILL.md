---
version: 0.3.0
name: video-loops
description: |
  Make a short seamless video loop for a website hero or app background with ImagineArt: a still in the page's look, animated with slow steady motion, joined end to start on this machine so the loop has no visible jump, then encoded small for desktop and mobile with a poster image and the video tag wired in. Use when: "background video for my hero", "looping video", "seamless loop", "ambient motion behind the headline", "animated background". NOT for: a social reel or ad (use social or ads-create), animating a photo for its own sake (use animation), a film or story (use story). Skills named here that are not installed are not part of this plugin: say so instead of calling them.
---

# Video loops

A 4 to 8 second background loop made with ImagineArt, made seamless and small on this machine, and wired
into the page. Follow `references/imagineart-tools.md` for every hand-off; the loop, encoding and embed
commands are in `references/loop-encode.md`.

## Before anything: the ImagineArt tools

If `generate_video` is not available in this conversation, tell the user to connect ImagineArt: sign in to the ImagineArt plugin's connection (in Antigravity, `/plugin`, expand imagineart, Sign in; in Claude Code, `/mcp`), or install the ImagineArt plugin from their agent's marketplace, then stop.

## 1. Read the project, then ask only what is missing

Look before asking: the hero section and its size, the palette, any existing hero image (it can be the
start frame), the stack, and where media lives. Check that `ffmpeg` and `ffprobe` are installed before
anything is generated; if not, say which to install and stop.

Ask once for what is still unknown: what moves (clouds drifting, light through leaves, slow abstract
gradients, a product turning), the frame (16:9 desktop; 9:16 too if the mobile layout needs its own), and
whether text sits on top (then the motion stays calm and dark or light enough under it).

## 2. Show the plan and the cost, then wait

- **The start frame:** an existing image from the project, or one `generate_image` in the page's palette
  with "no text, no logos, no people" and calm space where the headline sits.
- **The clip:** one `generate_video` with that frame as the one `image_url`, the model unset unless the user
  names one, `duration` 6 or 8 (as the model lists), and a prompt of slow, continuous, even motion:
  "camera locked or a very slow drift, no cuts, no camera shake, no flashes, no new objects entering".
- **The loop:** made on this machine with a crossfade from the end into the start; the finished loop is
  about one second shorter than the clip. `generate_video` takes no end frame, so the join is made here.
- **The files:** `hero-loop.mp4`, `hero-loop.webm`, `hero-loop-mobile.mp4`, `hero-loop-poster.jpg`.
- **The cost:** one image (if new) and one video of N seconds, and the balance from `get_balance`.

Ask: "Make the start frame now?" then, after the user approves it, "Make the N-second clip now?". Generate
nothing before a yes.

## 3. Generate

1. The start frame with `generate_image` at the clip's aspect ratio; save it and show it.
2. After the yes, `generate_video` with that frame's `mediaUrl` as `image_url` (an ImagineArt URL; a
   project image named in the plan is uploaded with `create_upload_link` first). Save the clip (see "Getting the files into the
   project") and check its duration and size with `ffprobe`.
3. A clip with a cut, a flash or a jump gets one retry with a calmer prompt, only after the user says yes to its cost. A clip
   that is right but off-colour is graded in `ffmpeg`, not regenerated.

## 4. Loop, encode and wire

Follow `references/loop-encode.md`: crossfade the end into the start, check the seam, encode a desktop MP4
(H.264) and WebM, a 720p mobile MP4, and a poster from the first frame; strip audio. Then wire it in with
`autoplay muted loop playsinline`, the poster, and a still for users who prefer reduced motion. Change only
the hero; keep its layout and classes.

## 5. Check and reply

Check each file's duration, size in pixels and KB (aim for under about 2 MB desktop and 1 MB mobile), and
look at frames around the seam. Then reply with the files written, the code changed, the credits used
(balance before and after), and anything not checked (for example, no dev server to look at the page at
375 px and desktop).

## Rules that protect the user

- Plan first, spend second, one stage at a time: nothing generated before a yes, nothing beyond what was
  agreed.
- No real people, brands or logos in the loop unless they are the user's.
- Motion that flashes more than three times a second is never used.
- Nothing is deployed: say the page needs the user's own build and deploy.

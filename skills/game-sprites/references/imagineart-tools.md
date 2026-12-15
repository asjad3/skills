# ImagineArt tools

How the developer skills (app-icons, hero-images, game-sprites, store-screenshots, voiceover, sfx,
video-loops) turn an approved plan into files in the user's project. Each tool's own description is the
authority on its arguments, models and allowed values; this file says which tool fits which job and the
rules every hand-off follows.

## Contents

- When the tools are missing
- Rules for every hand-off
- Which tool for which asset
- Getting the files into the project
- Local tools

## When the tools are missing

These skills need the ImagineArt tools (`generate_image` and the others below) connected in this
conversation. If they are not there, tell the user to connect ImagineArt: sign in to the ImagineArt plugin's connection (in Antigravity, `/plugin`, expand imagineart, Sign in; in Claude Code, `/mcp`), or install the ImagineArt plugin from their agent's marketplace. Then stop. Do not write prompts for another tool, draw the asset some other way, or carry on with a stand-in.

## Rules for every hand-off

1. **Plan first, then make.** Show the plan: what will be made, the organization, the model, how many
   generations, the balance, the file names and where they go. Generate only after the user says yes to that
   plan. The request itself is never the yes, even one that says "make it"; nor is silence, a default or a
   picked option.
2. **Say what it costs before spending.** Generations use the user's ImagineArt credits. State the number of
   generations and their kind (images, seconds of video, seconds of audio), and the balance from
   `get_balance`. The tools give no price per call: never invent a price or a credit figure. After the run,
   call `get_balance` again and report the credits used as the difference (`display` is whole credits;
   `current` counts hundredths of a credit, for small runs).
3. **Never widen what was agreed.** No extra variants, retries, enhancements, longer clips or higher
   resolutions without a new yes. A failed generation may only be retried after showing what changed and
   getting a new yes from the user for the retry and its credit cost.
4. **Organization, chosen once and passed every time.** Before the plan, call `select_organization` once so
   the user picks the organization to spend from (one the user already named in the chat is used as given).
   Pass that `org_id` on every call of the job: generation tools, `get_balance`, `create_upload_link`,
   `enhance_image`, `remove_background`. Never rely on an empty `org_id`. Name the organization (never the
   id) in the plan next to the balance, so the user sees whose credits are spent.
5. **Free plans.** On a free account only some models run (the `generate_image` description lists them). If
   the plan names a model the account cannot use, say so and offer one it can, before generating.
6. **The user's files.** Before uploading a logo, screenshot, sprite or photo, name the exact file path and
   say it goes to the chosen ImagineArt organization; upload only after a yes. Then call
   `create_upload_link` with the file name and size in bytes. Check the upload URL it returns starts with
   `https://async-upload-prod.` and is on `r2.cloudflarestorage.com` (ImagineArt's upload storage); if not,
   stop. Do not run the returned command as is: build it yourself with that URL in single quotes,
   `curl -sS --fail -X PUT -H 'Content-Type: <type>' --data-binary @'<file>' '<url>'`, then call
   `create_upload_link` again with the `upload_id`. Use `request_image_upload` only if that fails. Use photos
   of people only if they are the user or gave permission, never of a minor.
7. **Text stays exact.** Keep words, prices and headlines out of image and video prompts; set them in code
   or in the image on this machine afterwards, unless the user asks for text in the picture.
8. **Nothing is published.** These tools make files. Never say anything was uploaded to a store, deployed
   or posted.
9. **Do what the user asked.** A size, name, folder, model or count the user gives wins over the skill's
   defaults.

## Which tool for which asset

| The plan calls for | Tool |
|---|---|
| One image (an icon master, a hero, a background) | `generate_image` |
| Two or more images, options of one image included | `generate_image_batch`, one prompt each, at most 8 (`count` on `generate_image` can return a single image) |
| A cut-out with a transparent background | `generate_image` with `background: "transparent"` on a model that lists it, else `remove_background` |
| A larger, sharper version of an image | `enhance_image` |
| A video clip, or a still brought to life | `generate_video` (one `image_url` animates that still) |
| Several clips | `generate_video_batch`, at most 6 |
| A voice line or narration | `generate_speech`; voices from `list_options` (kind `voice`) |
| A sound effect, ambience or loop | `generate_sound_effect` (`duration` 0.5 to 22 s, `loop`) |
| A model's ratios, durations and resolutions | `list_options` (kind `image_model` or `video_model`) |
| The user's balance | `get_balance` |

## Getting the files into the project

Generation tools return at once with a progress card. To save a result:

1. Call `fetch_status` with the generation's id and `sync: true`. It waits up to about 45 seconds; a video
   often takes longer, so if it still says generating, call it again.
2. Download the finished file's URL (`mediaUrl` for images and video, the "Audio URL" line for speech and
   sound). Check it starts with `https://asset.imagine.art/`; if not, stop. Download it with
   `curl -fsSL -o '<file>' '<url>'` into a scratch folder.
3. Check the file before moving it into the project: its type and size in pixels or seconds
   (`sips -g pixelWidth -g pixelHeight` or `ffprobe`), and that it is not empty.
4. Process it locally (resize, convert, trim), then write the final files where the project keeps them.

If the machine cannot reach the file, say so; `create_download_link` gives the user a zip of up to 50
finished assets instead.

## Local tools

Resizing, converting and checking happen on this machine, not with more generations. Look for what is
installed: `sips` (macOS), ImageMagick (`magick`), Python with Pillow, `ffmpeg` and `ffprobe`. If what a
step needs is missing, say which tool to install and stop; never install anything without a yes.

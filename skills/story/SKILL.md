---
version: 0.3.0
name: story
description: |
  Plan and make stories with ImagineArt where characters, places and look stay the same: a story bible and character sheets, a storyboard shot as clips, or a picture book or comic. Use when: "keep this character consistent", "character sheet", "turnaround", "storyboard", "animated short", "music video", "picture book", "comic", "next episode". NOT for: a vertical short drama series (use short-drama), a reel (use social), an ad (use ads-create), or an explainer (use explain).
---

# Story: bible, shoot or book

Plan and make a story whose characters, places and look stay the same from the first image to the last: a
story bible with character sheets, a storyboard shot as clips, or an illustrated book. Pick the mode from the
request, load its file with `get_skill_file`, and follow its steps.

## Pick the mode from the request

| The user wants | Mode | Load |
|---|---|---|
| A story or series developed: logline, characters, world, one visual style; "keep this character consistent" | Bible | `references/story-bible.md` |
| A character sheet, turnaround or pose sheet | Bible, Steps 3 and 5 to 7 (the look block, then the sheet) | `references/story-bible.md` |
| A film, animated short, one drama or sitcom scene, trailer or music video: a storyboard, shot list, keyframes, then every shot as a clip with dialogue, sound and a cut | Shoot | `references/story-shoot.md` |
| The next episode or scene of a series with the same characters | Shoot, reusing the bible and sheets already made (find them with `show_assets`); never redesign a character between episodes | `references/story-shoot.md` |
| "Finalize the approved draft": approved keyframes, a board or a draft clip to finish | Shoot from Step 7: the approved frames become each clip's first image, at the final model and resolution | `references/story-shoot.md` |
| A picture book, board book, early reader, comic, graphic novel pages or a personalised story | Book | `references/story-book.md` |

The bible feeds the others. When a film or book is asked for and no bible exists, do not send the user
away: Shoot builds a short bible first (style block, a look block per character, a block per place), and Book
runs the bible's Steps 1 to 5 in short form. A user who arrives with their own keyframes and shot list starts
Shoot at its Step 7.

A single cinematic shot of a character already in a bible or sheet still passes that sheet as `image_url`.

Not this skill: a vertical short drama series of 60 to 90 second episodes (`short-drama`), a single clip with
no recurring characters (`generate_video`), a reel or TikTok (`social`), an ad (`ads-create`), an explainer or
lesson (`explain`), music or narration on its own (`sound`).

## What every mode shares

- Read `references/story-continuity.md` (the blocks, the sheets, reference order, first frames, drift) and follow
  `references/imagineart-tools.md` for every generation: plan and count first, generate after the yes, call
  tools with an empty `org_id`, let the cards update without polling.
- Keep everything in one organization: Seedance only takes references from it.

## Rules that protect the user (every mode)

- **Real people only with consent**: the user, or someone who agreed. Never a minor's likeness from a photo,
  including the user's own child; fictional child characters are fine.
- **Original characters and look.** No copyrighted characters, and no style imitated by naming a living
  artist, illustrator or studio. Describe the medium instead.
- **Spend only what was agreed.** No extra sheets, plates, keyframes, pages, alternates or retakes beyond the
  yes, and never add shots, lengthen clips, raise the resolution or upscale unasked.
- **Nothing is published.** Everything made is a file in the user's ImagineArt library (`show_assets`).

Each mode's file adds the rules specific to it.

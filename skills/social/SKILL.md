---
version: 0.3.0
name: social
description: |
  Make one piece of organic social content with ImagineArt: a post with caption and image, a carousel, or a reel, TikTok or Short with script, clips, music and captions. Use when: "make a post", "make a carousel", "turn this into a reel", "TikTok", "YouTube Short", "why do viewers drop off". NOT for: a content plan or calendar (use social-plan), paid ads (use ads-create), a talking avatar (use make-asset), or a remix of a reference video (use sabre).
---

# Social: post, carousel or reel

Make one piece of organic social content: the words and the plan first, a yes, then the visuals in ImagineArt.
Pick the format from what the user asked for, load that mode's file with `get_skill_file`, and follow its steps.

## Pick the mode from the request

| The user wants | Mode | Load |
|---|---|---|
| A post: a caption with one image, a quote or announcement graphic, one idea adapted to several platforms | Post | `references/social-post.md` |
| A carousel, a swipe post, a LinkedIn document, tips or steps as slides | Carousel | `references/social-carousel.md` |
| A reel, TikTok, Short or other short vertical video, "turn this into a reel", or why viewers drop off a published video | Reel | `references/social-reel.md` |

When the format is not named, choose it from the content and say which: one message is a post; a list, steps,
myths or a comparison is a carousel; a demonstration, a story or anything that needs motion is a reel. Ask only
when the content fits two formats equally.

Not this skill:

| The user wants | Use |
|---|---|
| A content plan or calendar, what performed, or a critique of a draft | `social-plan` |
| A paid ad, product shots or ad copy | `ads-create` |
| A person talking to camera from a photo and a script | `make-asset` (Talking avatar recipe) |
| A new edit in the style of a reference video | the `sabre` tool |

## What every mode shares

- **The brand**: voice, palette and style words come from the kit made with `brand-kit`, or from two or three
  past posts. Reuse them in every prompt.
- **The hand-off** follows the rules in `references/imagineart-tools.md`: show the plan and the asset count, generate
  after the yes, call tools with an empty `org_id`, let the progress cards update without polling, and never
  say anything was posted. The user downloads and publishes.
- **Limits and sizes** come from `references/social-platform-specs.md`, hooks and calls to action from
  `references/social-writing-rules.md`; each mode says which sections it needs.

## Rules that protect the user (every mode)

- **Never invent** statistics, quotes, testimonials, reviews, endorsements or results; every fact comes from
  the user's proof, with its source.
- **Disclose** paid, gifted and affiliate content upfront ("Ad" or "#ad" first, plus the platform's
  paid-partnership setting), and label realistic AI-generated media where the platform requires it
  (`references/social-writing-rules.md` section 8).
- **Permission** for any person or product photo used, never a minor. No living artist's style copied.
- **Spend only what was agreed**: say the count before generating, and never add images, slides or clips,
  lengthen them, raise the resolution or make extra versions unasked.

Each mode's file adds the rules specific to it.

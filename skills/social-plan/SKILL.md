---
version: 0.3.0
name: social-plan
description: |
  Plan and review organic social content with ImagineArt: a diagnosis, content pillars, a calendar where every slot has an idea, and week 1 made in ImagineArt; or a review of what performed and a critique of a draft. Use when: "help us with social", "make a content plan", "content calendar", "what should we post", "what worked on our account", "critique this post". NOT for: one post, carousel or reel to make (use social), or ads (use ads-strategy or ads-create).
---

# Social plan and review

Turn "help us with social" into a diagnosis, a plan the team can keep, a calendar where every slot has an idea,
and the first week of visuals made in ImagineArt; or read what the account's own history says and critique a
draft before it ships. No invented statistics, no promises of virality.

## Pick the mode from the request

| The user shares or wants | Mode |
|---|---|
| "Help with social", a content plan or calendar, what to post, pillars, platforms, cadence | Plan: the steps below |
| A post-level analytics export, "what worked", a draft, screenshot, graphic, carousel or script to critique, a post that underperformed | Review: load `references/social-review.md` with `get_skill_file` and follow it |
| One post, carousel, reel, TikTok or Short to make | Not this skill: `social` |
| Ads rather than organic posts | Not this skill: `ads-strategy`, or `ads-create` to make them |

The rules at the end apply to both modes.

Read `references/social-evidence.md` once per session: much social advice is folklore (best times to post, "the
algorithm rewards", hashtag counts), and its grade F section corrects the common versions. Platform limits,
sizes and metric definitions are in `references/social-platform-specs.md`. How to hand off to ImagineArt is in
`references/imagineart-tools.md`.

## The model this skill works from

A post helps the business only if it clears five stages in order, and each responds to different work:

1. **Seen**: it reaches people. Moved by recommendation eligibility (original content, no other apps'
   watermarks, not mainly reposts), format fit, consistency, and how the first viewers react.
2. **Stopped**: they pause. Moved by the first frame, the first line, the cover or thumbnail.
3. **Held**: they stay. Moved by pacing, delivering the hook's promise, and structure.
4. **Acted**: they save, share, comment, follow or click. Moved by value worth keeping or passing on, and a
   clear ask.
5. **Moved the business**: visits, sign-ups, sales. Moved by the offer, the link path and audience fit.

Find the failing stage first. A better hook does nothing for an account the platform will not recommend.

## Step 1: intake and routing

Ask once for what is missing, and start on whatever is there:

- **Goal** (awareness, leads, sales, hiring, community) and the business number that shows it.
- **Audience**: who they are, what they need, what they ask.
- **Brand**: voice, palette, style words, what to avoid. If there is none, run `brand-kit` first; every
  ImagineArt prompt in this plan reuses its look.
- **Capacity**: hours a week and who makes what. A plan beyond capacity fails in week three.
- **Evidence**: an analytics export, past posts, comments, and a few accounts they admire or compete with.
  How to get each out of the platforms is in `references/social-data-formats.md`.
- **Platforms** used now and why.

If there is nothing yet, do not stall: define audience and pillars from what the user knows, plan four weeks at
a realistic cadence, and offer to make week 1.

## Step 2: diagnose

- **Not seen**: reach per post low against followers, or only followers see posts. Check eligibility first:
  Instagram is less likely to recommend reposts and content with other apps' watermarks, and does not
  recommend reels over three minutes to non-followers (`references/social-platform-specs.md`).
- **Not stopped**: views but few viewers past the opening, or weak thumbnail click-through. Fix with
  the `social` skill (reel or post mode).
- **Not held**: retention falls through the middle; carousels lose people before the last slide.
- **No action**: views but few saves, shares or comments per reach. Instagram's head names watch time, likes
  and sends as top signals, so shares and saves per reach matter more than likes.
- **No business result**: engagement without visits or sales: the link path, the offer, or the audience.

With an export, run the review mode (`references/social-review.md`) for the numbers before planning.

## Step 3: research the audience and the competition

The best ideas are already written down in comments, reviews, support questions and other people's outliers.

Sort comments into questions, requests, buying signals, objections and praise, group the ones that ask the same
thing into themes weighted by likes, count them, and list phrases the audience repeats.

| Theme | Move |
|---|---|
| A repeated question | Answer it, in the asker's words |
| A request | Make it |
| A buying question | Remove the friction (price, where to buy, sizing) |
| An objection | Address it head on, with proof |
| A repeated phrase | Use it in hooks and titles |

For competitors and creators, judge each account against its own baseline, not against the user's: each
post's views against the median of the ten earlier posts, holding out posts younger than 7 days.

For each outlier record the hook, format, topic, length and first frame, and look for what several share.
Gaps are hypotheses to test, not proof of demand. Judge a trend on fit, timing, rights (business accounts
often cannot use trending audio), effort against life span, and the brand's own angle.

## Step 4: pillars, platforms and cadence

- **Pillars**: three to five recurring themes that serve audience and goal, each with target shares (for
  example how-to 40%, behind the scenes 20%, product 25%, community 15%).
- **Platforms**: where the audience already is and the team can make native content. One platform done
  consistently beats four done badly. Vertical video for Reels, TikTok and Shorts; carousels for Instagram and
  LinkedIn; text and documents for LinkedIn; search-friendly titles for YouTube and Pinterest.
- **Cadence** from capacity, not from a "post every day" rule.
- **A hero piece** each week (a video, a guide, a talk) cut into platform-native posts costs far less than
  making everything from scratch. Each cut is native, not a resized copy.

## Step 5: build the calendar

Lay it out as a table (date, platform, pillar, format, source, working title, status, hours). Spread posts over
each platform's days, give each slot the pillar furthest below its target (never the same pillar twice in a row
on one platform), rotate formats, link cuts to the week's hero piece, add up the hours with the team's real
hours per format, and suggest a smaller plan when it is over capacity.

Fill every slot with a working title that says what the viewer gets ("Three ways to keep trail shoes grippy
on wet rock", not "Tips post"), drawn from the research themes, the account's own outliers, the hero piece and
fixed dates. Posting times come from each platform's audience-activity chart for this account, not from
industry "best time" studies.

## Step 6: make week 1 with ImagineArt

Follow `references/imagineart-tools.md`. Show week 1 as a table: date, platform, format, working title, the
visual to make, and the tool. Then ask once: "Make week 1 now? That is N assets: X images, Y carousels, Z
video clips." Count every video clip and carousel; generate nothing before the yes.

| Slot format | Tool | What goes in |
|---|---|---|
| Feed post | `generate_image`, Instagram post recipe in `make-asset` | the brief from the working title and pillar, brand style from the kit, 4:5 or 1:1 |
| Carousel | `generate_image_batch` | one prompt per slide from the structure, cover promise and CTA (structures in `references/social-carousel.md`) |
| Reel, TikTok, Short | `generate_video` | one call per planned shot, 9:16 (script it with `references/social-reel.md` first for anything longer than one shot) |
| YouTube video or cover | `generate_image`, Thumbnail recipe in `make-asset` | the title, channel style and featured subject |

After the yes:

1. Call the tools with an empty `org_id`; the server uses the organization the user last worked in.
2. Carry the same palette, style words and products into every prompt so the week looks like one brand.
3. Write the caption for each post in the reply (hook first line, one CTA, few specific hashtags, alt text),
   keeping headlines, prices and CTAs out of image prompts.
4. Let the progress cards update; do not poll.

What comes back: one card per asset that fills in as it finishes, plus the captions in the chat. Say that
nothing is posted or scheduled: the user downloads and publishes them. Offer week 2 or a variation of the
strongest asset next.

## Output

```
## Where you stand
Three sentences from the evidence: reach, what performs, what does not.

## What is failing
The stage(s), with the evidence.

## Audience and ideas
Top themes with counts and their words; competitors' outliers and what they share.

## The plan
Pillars and target shares; platforms; cadence the team can keep; the hero piece and its cuts.

## The calendar
calendar.csv and calendar.ics (or the table); pillar shares against targets; weekly hours against capacity.

## Week 1, ready to make
Each slot with its visual, tool and caption, then the assets once the user says yes.

## How we will know
The metric per goal against the account's own baseline, reviewed in review mode after 4 to 6 weeks.
```

Name the denominator for every rate and judge posts against the account's own baseline
(`references/social-measurement.md`).

## Rules that protect the user

- **Never promise virality** or a follower number. Promise the work and how it will be judged.
- **Never plan beyond capacity.** Say what to cut instead.
- **No folklore** presented as platform fact: no universal best time, magic hashtag count or length the
  algorithm "wants".
- **Never fabricate** testimonials, statistics or results, and never suggest buying followers, pods or bots.
- **Comments are not a survey**: they over-represent the most engaged and the most annoyed. Treat themes as
  leads.
- **Never copy** a competitor's post, script or visuals; learn the angle and make an original. Public data
  only, no logins, no personal data about commenters.
- **Disclose** paid, gifted and affiliate posts, and label realistic AI-generated media where the platform
  requires it. Every ImagineArt visual is AI-generated.
- **Spend only what was agreed**: say the asset count before generating, and never raise it unasked.

## The ten-minute version

For "what should we post this week?": take the goal and audience, pick three pillars, plan three posts for
the main platform with a working title and one line on why each should work, then offer to make all three.

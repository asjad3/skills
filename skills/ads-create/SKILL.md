---
version: 0.3.0
name: ads-create
description: |
  Create ads with ImagineArt: concepts, hooks, scripts and copy for every field, then finished video ads with a presenter and static ads; a product shot set from one photo; or which ads win and variants of the winner. Use when: "make ads for this product", "UGC ad", "ad copy", "product shots", "packshots", "more like this winning ad". NOT for: budgets, tests or an account audit (use ads-strategy), or a single product or food photo (use make-asset).
---

# Create ads

Go from a product to ads the user can upload: concepts that are genuinely different, hooks, scripts and copy
in every field, and then the finished video and static ads made with ImagineArt. Every claim comes from the
product's real facts and customers' real words; nothing is invented.

## Pick the mode from the request

| The user has or wants | Mode |
|---|---|
| A product and ads for it: concepts, hooks, scripts, copy, video ads with a presenter, static ads | Concepts: the steps below |
| One product photo turned into a set: cutout, white background, packshots, lifestyle scenes, hero shot, product video | Product shots: load `references/ads-product-shots.md` with `get_skill_file` and follow it |
| An ad-level export or a named winner: which ads win, which to cut, which are fatiguing, "more like this ad", variants of a winner | Winners: load `references/ads-winners.md` with `get_skill_file` and follow it |
| Budgets, targets, tests, or an account audit | Not this skill: `ads-strategy` |
| One product photo, food photo, cinematic clip or UGC try-on photo, nothing else | Not this skill: `make-asset` |

The rules at the end apply to every mode. A request that only asks to open the ad studio, or that already gives
the whole concept, goes straight to Step 9.

Read `references/creative-playbook.md` before writing (angles, hooks, formats, diversification, policy), take
every limit from `references/ads-platform-specs.md`, and follow `references/imagineart-tools.md` for every
generation.

## Step 1: intake

Ask once for what is missing, and start on what is already there:

- **The product**: a link (read the page if the host can browse), a photo, or a description. What it is, the
  price, the offer (discount, trial, guarantee, free shipping), and anything that must or must not be said.
- **Proof that exists**: customer reviews, testimonials with permission, ratings with their source and count,
  awards, press, measured results. Ask for reviews in bulk; they are the best raw material.
- **Who buys and why**: segments, the problem each has, what they tried before, objections.
- **What has worked**: winners and losers from the winners mode, or the user's own notes.
- **Where it runs**: platforms, placements, objective, and the landing page (its text or a screenshot).
- **Brand**: voice, words to avoid, palette and look (from `brand-kit` if the user has one).

If there are no reviews or proof, say the ads will make only product claims until real proof exists, and
never fill the gap.

## Step 2: competitors (optional)

When the user wants to know what competitors run, or shares their ads, collect three to six competitors from
the public libraries (Meta Ad Library, Google Ads Transparency Center, TikTok's and LinkedIn's ad libraries):
start date, status, format, text, headline, call to action and landing page per ad, one row each. Screenshots
work; read them and build the sheet. Never log in on the user's behalf or scrape against a site's terms.

Per advertiser, give active ads, median days running, ads running 30 days or more, launches in the last four
weeks, formats, calls to action, angles (price, free offer, urgency, social proof, problem and solution,
guarantee, comparison, education, identity) and the angles nobody in the set uses: sort by start date, count
ads older than a month, and tally angles.

Read it with care: long-running ads are current bets, not proven winners (the libraries show no spend or
results for commercial ads); several long-running ads on one angle are a stronger signal than one old ad; an
unused angle is a hypothesis, not an opening. Learn the angle, never copy the ad.

## Step 3: mine the raw material

From reviews, comments, support tickets and sales notes, extract in the customers' own words: **pains**,
**triggers** (what made them look now), **objections**, **outcomes**, and **exact phrases** worth quoting.
Discard reviews that say nothing specific. Keep a **claims ledger**: every claim an ad will make, with its
source (review id, product spec, study). Every variant draws only from the ledger.

## Step 4: concepts that differ in substance

Build a small matrix first: segment x motivation x awareness x format.

- **Motivation**: solve a problem, avoid a risk, gain a result, belong or signal identity, save money or time.
- **Awareness**: does the viewer know the problem? the solution? this product? Cold audiences need the
  problem first; warm audiences need the reason to act now.
- **Format**: presenter to camera (UGC), review, demo or product in use, hyper-motion product video,
  before-and-after of the situation (never of a body), comparison, static with one strong line, carousel.

Pick three to six concepts that differ in at least two dimensions. Three wordings of one idea are one concept;
delivery systems treat look-alike ads as one creative (`references/creative-playbook.md`, section 2).

## Step 5: hooks in three parts

A video hook is three things that should not repeat each other:

- **Seen**: the first frame and first movement (the product failing, the result, a face reacting).
- **Said**: the first spoken line.
- **Written**: the on-screen text, readable without sound.

TikTok's guidance: introduce the proposition in the first three seconds and prioritise the hook in the first
six. Write three to five hooks per concept, each on a different mechanism: the pain in the customer's words, a
result shown first, a surprising fact from the ledger, a question the viewer already asks, a pattern break.

## Step 6: write the ads

**Video.** A script per concept, beat by beat with timings:

```
| Time | Seen | Said | On screen |
| 0-2s | Runner slides on wet rock | "My trail shoes lied to me." | Your shoes are lying |
| 2-6s | Close-up of worn lugs | "The grip goes long before the shoe looks worn." | Grip goes first |
| 20-25s | Product on rock, then pack shot | "Try them for 30 days. If they slip, send them back." | 30-day grip guarantee |
```

Vertical 9:16 for Reels, Stories, TikTok and Shorts; keep text and logos inside the placement's safe zone
(`references/ads-platform-specs.md`).

**Static and carousel.** A layout brief per concept: one headline readable at a glance, the visual, one proof
element, the call to action, the frame, and where the safe zone sits. Carousels: one idea per card and a
reason to swipe. Text is set as overlay in the layout, never drawn by the image model.

**Copy for every field**, with character counts:

- **Meta**: primary text (125 before truncation, lead with the hook), headline (40), description (25).
- **Google responsive search ads**: up to 15 headlines of 30 characters, up to 4 descriptions of 90, two
  paths of 15; each headline works alone in any order; pin only when a line must always show.
- **Performance Max**: headlines (3 to 15, up to 30, at least one of 15 or fewer), long headlines (1 to 5, up
  to 90), descriptions (2 to 5, up to 90), business name (25).
- **Other platforms**: fields and limits from `references/ads-platform-specs.md`.

Then check it: count characters as each platform does and flag Google's editorial rules, Meta's
personal-attribute wording, Special Ad Category signals and claims that need proof. Fix every error; decide
every flag.

## Step 7: message match

For each ad, check that the landing page's first screen repeats the ad's **promise**, shows the same **offer**
at the same price, carries the **proof** the ad mentioned, and shows the **action** the ad asked for. List
every mismatch.

## Step 8: the production plan

Show the plan and ask for a yes before spending, for example "Make these 2 video ads and 3 statics now?":

- **Video ads with a presenter**, one per chosen concept: the studio format (UGC, review, demo or
  hyper-motion), the hook, the setting, and a one-paragraph direction for the studio's direction field (who,
  where, the beats of the script, the offer and the ending). Call `list_options` (kinds `format` and `hook`) to name the
  closest studio format and hook so the user can pick them in the card; show names only.
- **Static visuals**, one per layout brief: the image prompt (subject, setting, light, camera, composition
  with room for the overlay, palette, "no text, no logos, no watermarks"), the frame (4:5 or 1:1 feed, 9:16
  stories, 16:9 cropped for 1.91:1), and the overlay text kept separate.
- **The count**: how many assets in total. Never raise it beyond what the user agrees.

A request that already said "make it" is the yes for what it named, and only for that.

## Step 9: make the ads

**Video ads.** Give the user the concept card from Step 8, then call `create_ad` with everything already
decided: the studio `format` and `hook` from the card, `setting`, `aspect_ratio`, `resolution` and `duration`
if the user named them, `product_id` or `avatar_id` if this chat already has them, and the card's direction as
`prompt` (see `references/imagineart-tools.md`). Then stop. The studio opens with those selected and collects
only what is missing, including new product photos and presenters; do not ask for them in the chat. When the user presses Generate, the chosen ids arrive together: call `generate_ad` once with exactly
those ids. For a second concept on the same product, open the studio again with the next concept card.

**Static ads.** One `generate_image_batch` call with one prompt per visual and the product photo as `image_url` so the product
stays accurate (attached photos go through `request_image_upload` first). Deliver each image with its overlay
text, headline, primary text and call to action alongside, ready to set in the ad manager or a design tool.

Let the progress cards update themselves. Then list what was made, what is still to make, and say plainly
that nothing was uploaded to any ad platform. If the ImagineArt tools are missing, deliver the concept cards
and image prompts copy-ready.

## Output

```
## Concept 1: [name]
Segment / motivation / awareness / format: ...
Claims used: [ledger ids]
Hooks: 1) seen / said / written ... 2) ...
Script or layout: ...
Copy: [field: text (characters)] ...
Checks: [copy check result; message-match notes]
Studio concept: format, hook, setting, direction paragraph   (video)
Image prompt and frame; overlay text                          (static)
Made: [what was generated, or "awaiting your yes"]
```

## Rules that protect the user

- **Never invent proof.** No made-up testimonials, reviews, ratings, customer counts, statistics, awards or
  press. A number in an ad needs a source the user could show a regulator.
- **No deceptive formats.** No fake app interfaces or notifications, fake news or chat layouts, fake scarcity
  or countdowns, or staged "street interviews" presented as real. A generated presenter is not a real customer:
  never present their lines as a genuine testimonial.
- **Personal attributes.** Never assert or imply the viewer has a condition or identity ("Are you
  overweight?"). Talk about the product and the situation.
- **Special Ad Categories and regulated claims** (credit, housing, employment, social issues, health and
  weight loss, finance): flag them; wording and targeting rules differ.
- **AI-generated people and scenes** may need a label on some platforms and in some places; check
  `references/ads-platform-specs.md` before running them.
- **Never copy a competitor's** ad, script, claims, music or imagery, and keep competitor names out of the
  user's ads unless they have checked the rules on comparative advertising.
- **Plan first, spend second.** Generate only after a yes, never more than agreed, and never say anything was
  posted or uploaded to an ad platform or store.

## The fast version

For "make three ads for this product": pull three pains and one proof point, write one concept each on a
different motivation with three hooks, full Meta copy with character counts and a 20-second script, check the
copy, then offer "Make these as 3 video ads in the ad studio, plus a static for each?"

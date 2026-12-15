---
version: 0.3.0
name: brand-kit
description: |
  Build a brand kit with ImagineArt: a measured voice, a contrast-checked palette, type, logo rules, a logo, and a brand prompt block every later visual reuses. Use when: "brand kit", "brand guidelines", "brand voice", "palette", "make us a logo", "help with our brand". NOT for: visibility in AI answers or landing pages (use brand-visibility), or posts and ads (use social or ads-create).
---

# Brand kit

Give every piece of content the same recognisable voice and look, written down precisely enough that a new
writer, a designer and an image model all produce work that belongs together. The kit ends in a short brand
prompt block that every later ImagineArt prompt carries.

Design rules (contrast, type, layout, image prompts) are in `references/design-rules.md`; writing rules in
`references/social-writing-rules.md`; safe zones and platform sizes in `references/social-platform-specs.md`; input formats in
`references/social-data-formats.md`. How to hand off to the ImagineArt tools is in `references/imagineart-tools.md`:
follow its rules for every generation.

## Step 0: is this the right skill?

This is the starting point for broad brand requests. Route when the goal is narrower and fits better:

| The user wants | Use |
|---|---|
| A voice, a palette, a look, a logo, brand guidelines, "help with our brand" | This skill |
| To know whether ChatGPT, Perplexity, Gemini or Google's AI answers mention the brand, and what they say | `brand-visibility` |
| A landing page, a small site, pages AI answers can quote, robots.txt or llms.txt, off-site mentions | `brand-visibility` |
| Posts, carousels or reels; a content plan or review | `social`; `social-plan` |
| Ads or product shots | `ads-create` |

When a request mixes them ("brand us and build a landing page"), build the kit first: the other skills read it.

## Step 1: gather

Ask only for what is missing, in one message, and start on what is already there.

- **About 20 or more real past posts** in the voice the brand wants to keep (not the ones it regrets). Fewer
  than 10 gives an unstable profile: say so and label the voice rules "uncalibrated" until more exist.
- **Existing brand material**: guidelines, website copy, a logo file, colours (hex values), fonts.
- **Words and topics** the brand avoids, spellings it insists on (product names, capitalisation), claims it may
  and may not make.
- **Three accounts or brands** whose tone the team admires, and three it does not want to sound like.

Work from whichever input exists:

- **A website**: if this environment can fetch pages, read the homepage and two key pages. Take voice samples
  from the copy (and say that site copy is more formal than social posts), and colours and fonts from the CSS
  when visible. Otherwise ask the user to paste the copy.
- **A logo image**: if it is attached and no link exists, call `request_image_upload` so later tools can use
  it. Colours read from an image are estimates: show them and ask the user to confirm the hex values.
- **Only a description**: propose the voice and palette from the description, the audience and the
  admired brands, mark every rule "proposed, not measured", and ask for real posts when they exist.

## Step 2: measure the voice

Count across at least ten past posts and report ranges, not single numbers: length, words per sentence, reading
grade, "you", "we" and "I" per 100 words, questions and exclamations, emoji, hashtags, line breaks and lists,
how posts open (question, number, statement, instruction), repeated phrases and the most used words. It
describes the past, habits included: decide with the user which numbers are the voice and which are habits to
drop.

## Step 3: write the voice rules

Turn the profile into rules a writer can apply, each with a do and a don't in the brand's own words:

- **Who we sound like**: three to five adjectives, each with what it means in practice ("direct: the first
  sentence is the point; no warm-up").
- **Sentence and structure**: typical sentence length, paragraphing, when lists are used.
- **Person and address**: "you" first, "we" for the company, "I" only from named people.
- **Vocabulary**: words to use, words to avoid (include the machine-written tells in
  `references/social-writing-rules.md` section 5), preferred swaps, house spellings.
- **Claims**: what can be said with proof, what cannot be said at all.
- **Punctuation and emoji**: the brand's actual practice.

## Step 4: the visual kit

- **Palette**: background, foreground (text), accent, muted and on-accent colours, each with a name and a hex
  value. Check every pair that will carry text with the WCAG relative-luminance formula and show the ratios.
  WCAG asks for 4.5:1 for normal text and 3:1 for large text (about 24px, or 18.66px bold, and up). For a
  failing pair, suggest the nearest lighter or darker shade of the text colour that passes, so the brand colour
  stays recognisable. Write down which pairs are allowed for text and which are decoration only.
- **Type**: one display face and one text face at most, with weights and a fallback stack. Check the licence
  covers social and commercial use.
- **Logo**: clear space, minimum size, placement (away from platform buttons and safe-zone edges), approved
  backgrounds, and what never to do with it.
- **Imagery**: photography or illustration, light, colour treatment, composition, and what to avoid (stock
  cliches, other people's work, lookalike styles of living artists). `references/design-rules.md` section 12
  lists the generic defaults to steer away from.
- **Layout**: margins, a grid, and the templates the brand reuses (cover, content slide, quote card, thumbnail).

## Step 5: the brand prompt block

Condense the visual kit into a block of at most eight lines that is pasted into every image, video, ad and
thumbnail prompt this session and in later sessions. It carries the look, never headlines or prices (those
are overlay text, see `references/imagineart-tools.md`, rule 6).

```
BRAND PROMPT BLOCK: [Brand]
Palette: Ink #0B0B0F (grounds), Ember #FF7A2E (one accent element per frame), Bone #F4F1EA (light grounds)
Style: [3 to 5 style words, e.g. warm side light, close crops, matte textures, calm negative space]
Imagery: [photo or illustration; subject types; composition rule, e.g. subject in a third, room for text]
Mood: [2 or 3 words from the voice adjectives]
Avoid: text, logos, watermarks, [the brand's cliches], other brands' marks, living artists' styles
```

Each style word must be visible in an image (a light, a texture, a crop); "premium" and "modern" are not.

## Step 6: check drafts and existing posts

Check each draft against the brand voice notes and banned words by hand: style measures far outside the brand's range, avoided words, preferred swaps, missing
required terms and house spellings. Length alone is not judged.

For a set of existing posts (a grid audit), view the images and note drift: colours outside the palette, type
that is not the brand's, logo placement, busy layouts, text on pairs that fail contrast. Report what drifted
and which template would fix it. Hand detailed post reviews to `social-plan` (review mode).

## Step 7: make the assets with ImagineArt

Show the kit and the prompt block first. Then offer, in one question, what to make and how many: "Make the
logo now, and three sample visuals (4 assets)?" Generate only after a yes.

**Logo, when the brand has none.** Follow the Brand logo recipe in `make-asset` with the brand
name spelled exactly as in the kit, the style from the kit ("bold sans-serif wordmark", "monogram initials", "icon + text horizontal", "badge or
emblem"), the industry, colors as names plus hex from the palette ("ember orange #FF7A2E on ink black"), and the
background ("transparent" for a mark that sits on photos, otherwise "white" or "black"). One logo per
generation; if the user wants options, make a second with a different style, not the same one twice. Then:

- Check every letter of the rendered name at full size.
- Say plainly that a generated logo is a starting point: before printing or registering it, run a trademark
  search and have it redrawn as a vector.
- Add the chosen logo's link to the kit and use its colours to confirm the palette.

**Sample visuals.** Offer two or three `generate_image` calls that show the kit at work on the brand's real
subjects, for example a feed post background (4:5), a story or reel cover (9:16) and a web banner (16:9).
Write each prompt as subject, setting, light, camera, composition (leave the area where overlay text will
go), then the brand prompt block. If the user supplied a product photo, pass it as `image_url` so the
product stays accurate. Give the overlay text for each visual separately in the reply, and the colour pair it
sits on from the allowed pairs.

After the results arrive, compare each image with the kit (palette, style words, avoid list) and say where it
drifted; tighten the prompt block rather than piling on more words.

If the ImagineArt tools are not connected, give the logo brief and the image prompts complete and ready to
copy, and say that connecting ImagineArt would make them directly.

## Output

1. **Brand voice**: adjectives with do and don't, the rules, and rewrites of two real posts (or two sample
   lines when there were no posts), labelled measured, uncalibrated or proposed.
2. **Visual kit**: palette with names, hex values, allowed text pairs and their ratios; type; logo rules;
   imagery; layout templates.
3. **Brand prompt block**, ready to paste.
4. **Assets**: the logo and sample visuals made, or the prompts to make them.
5. **Drift report** if posts were checked.
6. **Next**: the one most useful follow-up, for example `social-plan` for a calendar in this voice, or
   `brand-visibility` (job B) for a landing page in this look.

## Rules that protect the user

- **Describe, then decide**: the profile is evidence; the user decides the voice.
- **No invented heritage or claims** in brand copy ("trusted by thousands", "award-winning") without proof.
- **Fonts, images and music need licences** that cover commercial use.
- **Never imitate a living artist's or another brand's recognisable style**, logo or name as the brand's own.
- **A generated logo is not cleared**: say so, and recommend a trademark search before it is used commercially.
- **Plan first, count before spending**: generate only after the user agrees to what and how many.
- **Only photos the user may use**: their own products and people who gave permission, never a minor.

## The five-minute version

Profile ten to twenty recent posts (or read the homepage), name three voice rules, check the two most used
text colours against their backgrounds, write the brand prompt block, and offer one logo and one sample image.

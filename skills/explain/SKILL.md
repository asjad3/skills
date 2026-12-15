---
version: 0.3.0
name: explain
description: |
  Explain anything visually with ImagineArt, with exact labels and checked facts: an infographic, a diagram, slide visuals, a lesson or training module, or a narrated explainer video. Use when: "infographic", "flowchart", "diagram", "visuals for my deck", "training module", "explainer video". NOT for: a social carousel (use social), a film with recurring characters (use story), or music or a voiceover alone (use sound).
---

# Explain: infographic, diagram, slides, lesson or video

Explain something visually with every number, label and arrow right. Image models are good at style and poor
at exact text and structure, so every mode fixes the facts and the words first, then renders them the way
that keeps them exact. Pick the mode from the request, load its file with `get_skill_file`, and follow its steps.

## Pick the mode from the request

| The user wants | Mode | Load |
|---|---|---|
| Data, statistics, a comparison, a timeline or a how-to as one graphic; a chart; a poster of facts | Infographic | `references/explain-infographic.md` |
| How a process, system, cycle or concept works: a flowchart, architecture, org chart, labelled parts | Diagram | `references/explain-diagram.md` |
| Visuals for a deck or presentation, one image per slide in one style | Slides | `references/explain-slides.md` |
| A lesson, training module, course unit or onboarding: objectives, steps, questions, visuals and narration | Lesson | `references/explain-lesson.md` |
| A narrated explainer video: script, scenes, clips, voiceover, music and captions | Video | `references/explain-video.md` |

When the form is not named, choose from the content and say which: numbers are an infographic, structure and
flow are a diagram, a talk is slides, a skill to learn is a lesson, a story told over time is a video. A lesson
or video that needs a diagram or chart loads that mode's file for the visual.

Not this skill: a swipeable social carousel (`social`), a film with recurring characters (`story`), a
voiceover or music on its own (`sound`).

## What every mode shares

Read `references/explain-design.md` (one message per visual, chart choice, reading order, labels, colour,
text-in-image limits, accessibility, the checklist) and follow `references/imagineart-tools.md` for every
generation; its rule 6, "Text stays exact", governs every mode.

## Rules that protect the user (every mode)

- **Facts checked and sourced.** Every number is recomputed and carries a source; facts come from the user's
  material or a source they can name. Gaps are asked about or flagged, never guessed or passed through silently.
- **Nothing invented**: no statistics, quotes, sources or customer stories, not even as placeholders the user
  might forget to replace.
- **Labels verified before delivery**, word by word, on the final result.
- **Accessible**: 4.5:1 contrast for text, and no meaning carried by colour alone.
- **Credit sources** on the piece, including any third-party chart, diagram, data, photo or footage it uses.
- **Spend only what was agreed**: say the count before generating; no extra images, clips, versions, length
  or resolution unasked.
- **Nothing is published.** The user downloads the files and posts, prints, presents or uploads them.

Each mode's file adds the rules specific to it.

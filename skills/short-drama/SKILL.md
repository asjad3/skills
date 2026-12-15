---
version: 0.3.0
name: short-drama
description: |
  Make a vertical short drama series with ImagineArt: a premise engine, a cast of six faces at most, a season arc, and 60 to 90 second 9:16 episodes with a hook and a cliffhanger, shot and captioned with the same cast. Use when: "short drama", "micro drama", "vertical series", "next episode", "trailer or recap for my series". NOT for: a film, one scene or a picture book (use story), a reel (use social), or an ad (use ads-create).
---

# Short drama: a vertical series

Make a short drama: vertical episodes of 60 to 90 seconds, watched on a phone, each one a
hook and a single turn that ends on a question, built to be watched in order. Pick the
stage from the request, load its file with `get_skill_file`, and follow its steps.

## Pick the stage from the request

| The user wants | Stage | Load |
|---|---|---|
| A short drama, micro drama or vertical series started: the idea, the cast, how many episodes | Series | `references/drama-series.md` |
| An episode made, or the next one, from a series that already exists | Episode | `references/drama-episode.md` |
| An idea they already have checked, or a premise that keeps running out of story | Series, Steps 1 and 2 only | `references/drama-series.md` |
| Episodes already shot, and now a trailer, a cold open or a recap | Episode, Step 7 | `references/drama-episode.md` |

Series runs once, at the start. Episode runs again for every episode after it. A user who
arrives with a premise and a cast already written starts at Episode, after Series Step 5
has been done in short form so the blocks and sheets exist.

## What makes this its own skill

A short film is told once. A short drama has to keep going, so the work splits differently:

- **Vertical, 9:16**, including every character sheet and location plate, so nothing is
  reframed later.
- **60 to 90 seconds an episode**, 20 to 80 episodes a season.
- **The hook is the first 3 seconds.** There is no patient opening.
- **One turn an episode.** Two turns is two episodes.
- **Every episode ends on a question**, never on a resolution.
- **The premise is an engine**, not a plot: it has to produce fifty conflicts.
- **Six recurring faces at most.** Every face is a sheet that has to hold for a whole
  season, and the seventh is where drift starts.

Not this skill: a film, an animated short, one drama or sitcom scene, a trailer for
something that is not a series, or a picture book (`story`); a reel or TikTok (`social`);
an ad (`ads-create`).

## What both stages share

- **The craft is `story`'s.** Build the bible with `references/story-bible.md`, read
  `references/story-continuity.md` for the blocks, sheets, reference order and drift, and
  shoot every episode with `references/story-shoot.md`. This skill does not restate any of
  it; it holds what the format changes.
- Follow `references/imagineart-tools.md` for every generation: plan and count first,
  generate after the yes, call tools with an empty `org_id`, let the cards update without
  polling.
- Keep the whole series in one organization. Seedance only takes references from it, and a
  season that moves orgs loses its cast.

## Rules that protect the user

- **Real people only with consent**: the user, or someone who agreed. Never a minor's
  likeness from a photo, including the user's own child; fictional child characters are
  fine.
- **Original premise and look.** Naming a real series as the brief is not a brief. Take
  the format and write a new engine, and never imitate a style by naming a living artist
  or studio.
- **Spend only what was agreed.** An approved episode is one episode. Never make the next
  one because the series exists, and never batch a season.
- **Nothing is published.** Everything made is a file in the user's ImagineArt library
  (`show_assets`), ready for them to post themselves.

Each stage's file adds the rules specific to it.

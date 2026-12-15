---
version: 0.3.0
name: brand-visibility
description: |
  Measure and improve how ChatGPT, Perplexity, Gemini and Google's AI answers mention a brand: share of voice and citations, then fixes for crawler access, quotable pages and off-site mentions, with visuals made in ImagineArt. Use when: "are we visible in AI answers", "can ChatGPT crawl us", "robots.txt", "llms.txt", "make this page AI-ready", "landing page". NOT for: a voice, palette, logo or guidelines (use brand-kit).
---

# Brand visibility in AI answers

Find out how ChatGPT, Perplexity, Gemini and Google's AI answers treat the brand, then make the brand
reachable, quotable and worth recommending there. Pick the mode from the request, load its file with
`get_skill_file`, and follow it.

## Pick the mode from the request

| The user wants | Mode | Load |
|---|---|---|
| "How visible are we in AI answers?", share of voice against competitors, what AI says or cites about the brand, wrong facts or tone in answers | Measure | `references/brand-ai-visibility.md` |
| "Can ChatGPT crawl us?", robots.txt, llms.txt, AI bots blocked, AI traffic in logs, page source checks | Fix, job A (access) | `references/brand-geo.md` |
| A landing page, a small site, a product, pricing, comparison, alternatives or use-case page, an article, "make this page AI-ready" | Fix, job B (pages and sites) | `references/brand-geo.md` |
| Best-of lists, publishers, review sites, Reddit, Wikipedia, YouTube descriptions, social bios, share tags | Fix, job C (off-site and social) | `references/brand-geo.md` |
| A voice, a palette, a logo or brand guidelines | Not this skill: `brand-kit` |

- **Only a brand and a domain**: start Measure (its Steps 1 and 2) and run job A meanwhile to check crawler
  access.
- **Run A before B** whenever the site's access is unknown: rewriting pages does nothing for a site whose
  retrieval crawler receives a 403.
- **A Measure plan already exists**: work its items in its order; each names its job.
- **After fixes**: re-measure the same questions in Measure mode after about four weeks.

## The model both modes work from

Three things must happen before a brand benefits from an AI answer, and each responds to different work:

1. **Retrieved**: the engine can fetch and index the brand's pages (crawler access, snippet controls,
   server-rendered text, ordinary search visibility). Job A.
2. **Cited**: once a page is in context, the answer uses it (answer-first passages, specifics, sources). Job B.
3. **Recommended**: the answer names the brand as a choice. Moved mostly by what the rest of the web says:
   reviews, forums, video, publishers, comparison pages. Job C.

Find which stage is failing first, because the fixes do not transfer.

## Rules that protect the user (both modes)

- **Never promise a lift or a rank.** No study supports a forecast (`references/geo-evidence.md`, A4). Promise
  the precondition: "this makes the page reachable, quotable and checkable."
- **No fabrication, no manipulation**: never invent a statistic, review, rating or quote, and never suggest
  fake reviews, astroturfed posts or undisclosed paid placements. Engines cross-check and platforms ban it.
- **Ask before spending**: paid tools, APIs, placements and image generations get their cost or count stated
  and a yes first.

Each mode's file adds the rules specific to it.

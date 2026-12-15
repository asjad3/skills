---
version: 0.3.0
name: ads-strategy
description: |
  Plan or audit paid ads from the user's own numbers: targets from margin, budget split, pacing and tests sized before launch, or an account audit of structure, waste, tracking and what to cut. Use when: "help with our ads", "what CPA can we afford", "budget split", "how big should this test be", "audit our ad account", "wasted spend". NOT for: making ads, copy or product shots (use ads-create).
---

# Ads strategy: plan or audit

Decide what the ad account should do next from the user's own numbers: what a customer can cost and where the
budget goes, or what is wrong in the account and what to cut. Pick the mode from what the user has, load its
file with `get_skill_file`, and follow its steps.

## Pick the mode from the request

| The user has or wants | Mode | Load |
|---|---|---|
| Margin, prices, a budget or goals: targets, break-even, budget split, pacing, scaling, whether ad sets can learn, sizing or reading a test | Plan | `references/ads-plan.md` |
| A broad "help with our ads" and no exports yet | Plan (it finds the failing stage first) | `references/ads-plan.md` |
| Account exports or screenshots: what is wrong, wasted spend, what to cut, search terms, tracking, UTMs, a performance report | Audit | `references/ads-audit.md` |

Not this skill: ads to make (concepts, copy, video or static ads), product shots, or which individual ads win
and variants of them all go to `ads-create`.

## What both modes share

- Read `references/ads-measurement.md` before stating any CPA, ROAS or "real" change, and take platform facts
  (learning thresholds, budget rules, test limits) from `references/ads-platform-specs.md`, never from memory.
  Export steps per platform are in `references/ads-data-formats.md`.
- Compute in the reply, or with code execution if the host offers it.
- Each mode ends by offering the next step: the other mode, or `ads-create` for the creatives.

## Rules that protect the user (both modes)

- **Never touch a live account** or imply a change was made. Recommend; the user applies every change.
- **No folklore thresholds** presented as platform rules (a "20% budget rule", a fixed frequency cap, "never
  more than N ads"): use the platform's documented figures or the account's own data
  (`references/ads-evidence.md`, grade F).
- **Attribution is not causation**: never present platform-attributed conversions, MER or platform ROAS as
  profit or as proof the ads caused the sales.
- **Say what the data cannot support**: thin data gets a range, a missing export is an unknown.

Each mode's file adds the rules specific to it.

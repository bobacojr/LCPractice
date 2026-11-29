# Week 09: Code folding engine

**Phase:** Phase 3: Applied engineering (weeks 9-12) | **Status:** Outlined (not yet developed) | **Budget:** ~8 hours

> **This week is only an outline.** It is transcribed from the roadmap. The full module (curated resources, assignment specifications with acceptance criteria, knowledge checkpoints, weekly review and progress tracking) will be developed when you approach this week, refined by your progress and the knowledge gaps you have shown. Please do not start it from this outline alone; ask your mentor to develop it first.

## Roadmap outline

- **Study:** Parsing, source offsets, nested ranges, immutable source vs derived view, state ownership and test design.
- **LeetCode** (numbers and titles from the roadmap; direct links are added and verified when the week is developed):
  - 71. Simplify Path (M)
  - 394. Decode String (M)
  - 20. Valid Parentheses (E / revisit)
- **Implement:** Build a code-folding module: parse brace blocks; collapse/expand by original offset; render visible source. No UI required.
- **Acceptance tests (focus):** Nested folding state survives parent expansion; multiple blocks; invalid offsets; unmatched braces. Stretch: ignore comments and strings.
- **Recall / explain:** Redesign for edits or line numbers; explain which state remains immutable and why.
- **Career lab (Revision 3):** Independent debugging of a seeded code-folding or diff defect ([`labs/debugging/`](../../labs/debugging/README.md)).

Labels: E = Easy, M = Medium, H = Hard. "Revisit" = repeat from memory. "Stretch"/"optional" = skip if core work needs more time.

## When this week is developed it will contain

`README.md` (overview, schedule, completion criteria), `STUDY.md` (curated resources and checkpoints), `leetcode/`, `implementations/` and/or `projects/` (specifications with acceptance criteria), `REVIEW.md`, `PROGRESS.md` and `notes.md`, following [`templates/`](../../templates/).

## Navigation

[Previous: Week 08 - Dynamic programming and routes](../../month-02-algorithms/week-08-dynamic-programming-and-routes/README.md) | [Next: Week 10 - Diff engine](../week-10-diff-engine/README.md) | [Phase overview](../README.md) | [Roadmap](../../ROADMAP.md)

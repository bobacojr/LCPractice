# Week 10: Diff engine

**Phase:** Phase 3: Applied engineering (weeks 9-12) | **Status:** Outlined (not yet developed) | **Budget:** ~8 hours

> **This week is only an outline.** It is transcribed from the roadmap. The full module (curated resources, assignment specifications with acceptance criteria, knowledge checkpoints, weekly review and progress tracking) will be developed when you approach this week, refined by your progress and the knowledge gaps you have shown. Please do not start it from this outline alone; ask your mentor to develop it first.

## Roadmap outline

- **Study:** Common prefix/suffix, matching anchors, recursive decomposition, sequence alignment, LCS, duplicate lines.
- **LeetCode** (numbers and titles from the roadmap; direct links are added and verified when the week is developed):
  - 14. Longest Common Prefix (E)
  - 1143. Longest Common Subsequence (M)
  - 392. Is Subsequence (E)
- **Implement:** Build a line-based diff CLI that emits unchanged, deleted and added lines. Start with shared anchors; compare LCS as a stretch.
- **Acceptance tests (focus):** Handle empty files, identical input, insertions, deletions and duplicate lines; reconstruct target from original + diff.
- **Recall / explain:** Explain termination and why anchor-based diffs may be valid without being minimal.

Labels: E = Easy, M = Medium, H = Hard. "Revisit" = repeat from memory. "Stretch"/"optional" = skip if core work needs more time.

## When this week is developed it will contain

`README.md` (overview, schedule, completion criteria), `STUDY.md` (curated resources and checkpoints), `leetcode/`, `implementations/` and/or `projects/` (specifications with acceptance criteria), `REVIEW.md`, `PROGRESS.md` and `notes.md`, following [`templates/`](../../templates/).

## Navigation

[Previous: Week 09 - Code folding engine](../week-09-code-folding-engine/README.md) | [Next: Week 11 - In-memory database](../week-11-in-memory-database/README.md) | [Phase overview](../README.md) | [Roadmap](../../ROADMAP.md)

# Week 11: In-memory database

**Phase:** Phase 3: Applied engineering (weeks 9-12) | **Status:** Outlined (not yet developed) | **Budget:** ~8 hours

> **This week is only an outline.** It is transcribed from the roadmap. The full module (curated resources, assignment specifications with acceptance criteria, knowledge checkpoints, weekly review and progress tracking) will be developed when you approach this week, refined by your progress and the knowledge gaps you have shown. Please do not start it from this outline alone; ask your mentor to develop it first.

## Roadmap outline

- **Study:** Entity modeling, key uniqueness, CRUD, indexes, interfaces, invariants, TTL, time abstraction.
- **LeetCode** (numbers and titles from the roadmap; direct links are added and verified when the week is developed):
  - 146. LRU Cache (M)
  - 380. Insert Delete GetRandom O(1) (M)
  - 208. Implement Trie (Prefix Tree) (M / optional)
- **Implement:** Build a key-value engine with put/get/delete, optional TTL and simple prefix or secondary-index queries.
- **Acceptance tests (focus):** Test overwrite, missing values, expiry with injected clock, index consistency and deterministic query results.
- **Recall / explain:** Compare a hash index to a sorted index; identify which queries each supports.
- **Career lab (Revision 3):** SQL lab — model orders, customers and jobs in PostgreSQL with constraints, joins, aggregates and pagination ([`labs/sql/`](../../labs/sql/README.md)).

Labels: E = Easy, M = Medium, H = Hard. "Revisit" = repeat from memory. "Stretch"/"optional" = skip if core work needs more time.

## When this week is developed it will contain

`README.md` (overview, schedule, completion criteria), `STUDY.md` (curated resources and checkpoints), `leetcode/`, `implementations/` and/or `projects/` (specifications with acceptance criteria), `REVIEW.md`, `PROGRESS.md` and `notes.md`, following [`templates/`](../../templates/).

## Navigation

[Previous: Week 10 - Diff engine](../week-10-diff-engine/README.md) | [Next: Week 12 - Resource allocation engine](../week-12-resource-allocation-engine/README.md) | [Phase overview](../README.md) | [Roadmap](../../ROADMAP.md)

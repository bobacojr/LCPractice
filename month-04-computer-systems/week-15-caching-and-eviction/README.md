# Week 15: Caching and eviction

**Phase:** Phase 4: Computer systems (weeks 13-16) | **Status:** Outlined (not yet developed) | **Budget:** ~8 hours

> **This week is only an outline.** It is transcribed from the roadmap. The full module (curated resources, assignment specifications with acceptance criteria, knowledge checkpoints, weekly review and progress tracking) will be developed when you approach this week, refined by your progress and the knowledge gaps you have shown. Please do not start it from this outline alone; ask your mentor to develop it first.

## Roadmap outline

- **Study:** LRU, TTL, memory bounds, cache-aside, invalidation, hit rate, synchronization and cache stampedes.
- **LeetCode** (numbers and titles from the roadmap; direct links are added and verified when the week is developed):
  - 146. LRU Cache (M / revisit)
  - 460. LFU Cache (H / optional)
- **Implement:** Extend the key-value engine into a Redis-inspired bounded cache. Implement LRU and TTL; add hit/miss metrics.
- **Acceptance tests (focus):** Verify recency on reads and writes, eviction order, expired entries and capacity; inject a fake clock.
- **Recall / explain:** Explain O(1) LRU operations and invalidation trade-offs; compare LRU vs LFU.
- **Career lab (Revision 3):** SQL performance lab — seed 100k–1M rows in PostgreSQL and compare `EXPLAIN (ANALYZE, BUFFERS)` before/after an index ([`labs/sql/`](../../labs/sql/README.md)).

Labels: E = Easy, M = Medium, H = Hard. "Revisit" = repeat from memory. "Stretch"/"optional" = skip if core work needs more time.

## When this week is developed it will contain

`README.md` (overview, schedule, completion criteria), `STUDY.md` (curated resources and checkpoints), `leetcode/`, `implementations/` and/or `projects/` (specifications with acceptance criteria), `REVIEW.md`, `PROGRESS.md` and `notes.md`, following [`templates/`](../../templates/).

## Navigation

[Previous: Week 14 - Concurrency](../week-14-concurrency/README.md) | [Next: Week 16 - Persistence and storage](../week-16-persistence-and-storage/README.md) | [Phase overview](../README.md) | [Roadmap](../../ROADMAP.md)

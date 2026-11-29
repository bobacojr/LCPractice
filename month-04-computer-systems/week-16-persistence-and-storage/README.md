# Week 16: Persistence and storage

**Phase:** Phase 4: Computer systems (weeks 13-16) | **Status:** Outlined (not yet developed) | **Budget:** ~8 hours

> **This week is only an outline.** It is transcribed from the roadmap. The full module (curated resources, assignment specifications with acceptance criteria, knowledge checkpoints, weekly review and progress tracking) will be developed when you approach this week, refined by your progress and the knowledge gaps you have shown. Please do not start it from this outline alone; ask your mentor to develop it first.

## Roadmap outline

- **Study:** Serialization, file I/O, append-only logs, recovery, fsync concept, indexing, B-tree concepts and durability.
- **LeetCode** (numbers and titles from the roadmap; direct links are added and verified when the week is developed):
  - 981. Time Based Key-Value Store (M)
  - 729. My Calendar I (M)
- **Implement:** Extend the key-value engine with an append-only log and replay on restart. Optional: periodic snapshots or compaction.
- **Acceptance tests (focus):** Restart and recover, preserve deletes, handle incomplete trailing records; document durability assumptions.
- **Recall / explain:** Explain what a write-ahead log guarantees and what it does not; compare hash vs B-tree indexes.
- **Career lab & checkpoint (Revision 3):** SQL transactions lab — observe a two-session concurrency anomaly and mitigate it ([`labs/sql/`](../../labs/sql/README.md)); Week 16 competency check ([`assessments/`](../../assessments/README.md)).

Labels: E = Easy, M = Medium, H = Hard. "Revisit" = repeat from memory. "Stretch"/"optional" = skip if core work needs more time.

## When this week is developed it will contain

`README.md` (overview, schedule, completion criteria), `STUDY.md` (curated resources and checkpoints), `leetcode/`, `implementations/` and/or `projects/` (specifications with acceptance criteria), `REVIEW.md`, `PROGRESS.md` and `notes.md`, following [`templates/`](../../templates/).

## Navigation

[Previous: Week 15 - Caching and eviction](../week-15-caching-and-eviction/README.md) | [Next: Week 17 - Messaging and job lifecycle](../../month-05-distributed-systems/week-17-messaging-and-job-lifecycle/README.md) | [Phase overview](../README.md) | [Roadmap](../../ROADMAP.md)

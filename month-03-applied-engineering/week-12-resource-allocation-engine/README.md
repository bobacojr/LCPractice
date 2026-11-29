# Week 12: Resource allocation engine

**Phase:** Phase 3: Applied engineering (weeks 9-12) | **Status:** Outlined (not yet developed) | **Budget:** ~8 hours

> **This week is only an outline.** It is transcribed from the roadmap. The full module (curated resources, assignment specifications with acceptance criteria, knowledge checkpoints, weekly review and progress tracking) will be developed when you approach this week, refined by your progress and the knowledge gaps you have shown. Please do not start it from this outline alone; ask your mentor to develop it first.

## Roadmap outline

- **Study:** Priority ordering, FIFO tie-breaking, partial allocation, request IDs, cancellation and state invariants.
- **LeetCode** (numbers and titles from the roadmap; direct links are added and verified when the week is developed):
  - 56. Merge Intervals (M)
  - 973. K Closest Points to Origin (M)
  - 295. Find Median from Data Stream (H / stretch)
- **Implement:** Build an in-memory allocator: submit/cancel requests, add capacity, fulfill requests by priority and arrival order, and report remaining demand.
- **Acceptance tests (focus):** Test equal-priority FIFO, partial fulfillment, cancellation, empty queues and conservation of capacity.
- **Recall / explain:** Why can a heap complicate arbitrary cancellation? Optional variant: simulated exchange order book or sparse-data reconstruction.
- **Career lab & checkpoint (Revision 3):** 45-min design of a reservation or resource allocator (concurrency, cancellation, constraints; [`designs/`](../../designs/README.md)) and Week 12 competency check ([`assessments/`](../../assessments/README.md)).

Labels: E = Easy, M = Medium, H = Hard. "Revisit" = repeat from memory. "Stretch"/"optional" = skip if core work needs more time.

## When this week is developed it will contain

`README.md` (overview, schedule, completion criteria), `STUDY.md` (curated resources and checkpoints), `leetcode/`, `implementations/` and/or `projects/` (specifications with acceptance criteria), `REVIEW.md`, `PROGRESS.md` and `notes.md`, following [`templates/`](../../templates/).

## Navigation

[Previous: Week 11 - In-memory database](../week-11-in-memory-database/README.md) | [Next: Week 13 - Networking and HTTP](../../month-04-computer-systems/week-13-networking-and-http/README.md) | [Phase overview](../README.md) | [Roadmap](../../ROADMAP.md)

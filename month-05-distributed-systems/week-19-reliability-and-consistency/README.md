# Week 19: Reliability and consistency

**Phase:** Phase 5: Distributed systems (weeks 17-20) | **Status:** Outlined (not yet developed) | **Budget:** ~8 hours

> **This week is only an outline.** It is transcribed from the roadmap. The full module (curated resources, assignment specifications with acceptance criteria, knowledge checkpoints, weekly review and progress tracking) will be developed when you approach this week, refined by your progress and the knowledge gaps you have shown. Please do not start it from this outline alone; ask your mentor to develop it first.

## Roadmap outline

- **Study:** Transactions, isolation, idempotency, retry/backoff, duplicate delivery, partial failure and eventual consistency.
- **LeetCode** (numbers and titles from the roadmap; direct links are added and verified when the week is developed):
  - 207. Course Schedule (M / revisit)
  - 57. Insert Interval (M)
- **Implement:** Capstone M3: introduce idempotency keys, retry limits, dead-letter handling and recovery after worker termination.
- **Acceptance tests (focus):** Demonstrate duplicate delivery and crash after commit before ack; prevent duplicate durable effects; document trade-offs.
- **Recall / explain:** Explain the failure window between database commit and message acknowledgment; outline outbox as a stretch.
- **Career lab (Revision 3):** Reliability design — identify DB/broker consistency gap, duplicate delivery and crash windows; record failure matrix and residual risks ([`designs/`](../../designs/README.md)).

Labels: E = Easy, M = Medium, H = Hard. "Revisit" = repeat from memory. "Stretch"/"optional" = skip if core work needs more time.

## When this week is developed it will contain

`README.md` (overview, schedule, completion criteria), `STUDY.md` (curated resources and checkpoints), `leetcode/`, `implementations/` and/or `projects/` (specifications with acceptance criteria), `REVIEW.md`, `PROGRESS.md` and `notes.md`, following [`templates/`](../../templates/).

## Navigation

[Previous: Week 18 - Scaling and load balancing](../week-18-scaling-and-load-balancing/README.md) | [Next: Week 20 - Observability and performance](../week-20-observability-and-performance/README.md) | [Phase overview](../README.md) | [Roadmap](../../ROADMAP.md)

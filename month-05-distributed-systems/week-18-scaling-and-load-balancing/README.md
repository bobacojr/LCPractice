# Week 18: Scaling and load balancing

**Phase:** Phase 5: Distributed systems (weeks 17-20) | **Status:** Outlined (not yet developed) | **Budget:** ~8 hours

> **This week is only an outline.** It is transcribed from the roadmap. The full module (curated resources, assignment specifications with acceptance criteria, knowledge checkpoints, weekly review and progress tracking) will be developed when you approach this week, refined by your progress and the knowledge gaps you have shown. Please do not start it from this outline alone; ask your mentor to develop it first.

## Roadmap outline

- **Study:** Stateless services, reverse proxies, horizontal scaling, connection pools, bottlenecks and load tests.
- **LeetCode** (numbers and titles from the roadmap; direct links are added and verified when the week is developed):
  - 239. Sliding Window Maximum (H / optional)
  - 703. Kth Largest Element in a Stream (E)
- **Implement:** Capstone M2: run two API instances behind a local reverse proxy and two workers against shared state using Docker Compose.
- **Acceptance tests (focus):** Show both instances handle traffic, jobs are visible across instances, and worker concurrency is bounded.
- **Recall / explain:** Explain which components can scale independently; measure throughput before and after scaling.

Labels: E = Easy, M = Medium, H = Hard. "Revisit" = repeat from memory. "Stretch"/"optional" = skip if core work needs more time.

## When this week is developed it will contain

`README.md` (overview, schedule, completion criteria), `STUDY.md` (curated resources and checkpoints), `leetcode/`, `implementations/` and/or `projects/` (specifications with acceptance criteria), `REVIEW.md`, `PROGRESS.md` and `notes.md`, following [`templates/`](../../templates/).

## Navigation

[Previous: Week 17 - Messaging and job lifecycle](../week-17-messaging-and-job-lifecycle/README.md) | [Next: Week 19 - Reliability and consistency](../week-19-reliability-and-consistency/README.md) | [Phase overview](../README.md) | [Roadmap](../../ROADMAP.md)

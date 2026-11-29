# Week 17: Messaging and job lifecycle

**Phase:** Phase 5: Distributed systems (weeks 17-20) | **Status:** Outlined (not yet developed) | **Budget:** ~8 hours

> **This week is only an outline.** It is transcribed from the roadmap. The full module (curated resources, assignment specifications with acceptance criteria, knowledge checkpoints, weekly review and progress tracking) will be developed when you approach this week, refined by your progress and the knowledge gaps you have shown. Please do not start it from this outline alone; ask your mentor to develop it first.

## Roadmap outline

- **Study:** Queue semantics, acknowledgments, at-least-once delivery, retries, dead-letter queues, job state machine.
- **LeetCode** (numbers and titles from the roadmap; direct links are added and verified when the week is developed):
  - 621. Task Scheduler (M)
  - 933. Number of Recent Calls (E)
- **Implement:** Capstone M1: create a small job API and worker using your chosen language, PostgreSQL and a broker (RabbitMQ or Redis Streams).
- **Acceptance tests (focus):** Submit a job, process it, persist result, expose status; document message schema and state transitions.
- **Recall / explain:** Explain at-most-once vs at-least-once delivery and why exactly-once effects require additional design.
- **Career lab (Revision 3):** Capstone design — estimate workload, define job API/schema and lifecycle, and implement validation + minimal owner/tenant access boundary ([`designs/`](../../designs/README.md)).

Labels: E = Easy, M = Medium, H = Hard. "Revisit" = repeat from memory. "Stretch"/"optional" = skip if core work needs more time.

## When this week is developed it will contain

`README.md` (overview, schedule, completion criteria), `STUDY.md` (curated resources and checkpoints), `leetcode/`, `implementations/` and/or `projects/` (specifications with acceptance criteria), `REVIEW.md`, `PROGRESS.md` and `notes.md`, following [`templates/`](../../templates/).

## Navigation

[Previous: Week 16 - Persistence and storage](../../month-04-computer-systems/week-16-persistence-and-storage/README.md) | [Next: Week 18 - Scaling and load balancing](../week-18-scaling-and-load-balancing/README.md) | [Phase overview](../README.md) | [Roadmap](../../ROADMAP.md)

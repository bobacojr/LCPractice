# Week 13: Networking and HTTP

**Phase:** Phase 4: Computer systems (weeks 13-16) | **Status:** Outlined (not yet developed) | **Budget:** ~8 hours

> **This week is only an outline.** It is transcribed from the roadmap. The full module (curated resources, assignment specifications with acceptance criteria, knowledge checkpoints, weekly review and progress tracking) will be developed when you approach this week, refined by your progress and the knowledge gaps you have shown. Please do not start it from this outline alone; ask your mentor to develop it first.

## Roadmap outline

- **Study:** TCP vs UDP, sockets, connections, request/response framing, HTTP headers, status codes and timeouts.
- **LeetCode** (numbers and titles from the roadmap; direct links are added and verified when the week is developed):
  - 443. String Compression (M)
  - 8. String to Integer (atoi) (M)
- **Implement:** Build a minimal TCP server that accepts a limited HTTP/1.1 request and returns a response. Support GET only initially.
- **Acceptance tests (focus):** Test valid requests, malformed input, unknown path, timeout and bounded request size; document unsupported protocol features.
- **Recall / explain:** Trace a request from client to socket to handler; explain TCP streams vs message boundaries.
- **Career lab (Revision 3):** Design a small authenticated CRUD API — validation, error contracts, access checks and service boundaries ([`designs/`](../../designs/README.md)).

Labels: E = Easy, M = Medium, H = Hard. "Revisit" = repeat from memory. "Stretch"/"optional" = skip if core work needs more time.

## When this week is developed it will contain

`README.md` (overview, schedule, completion criteria), `STUDY.md` (curated resources and checkpoints), `leetcode/`, `implementations/` and/or `projects/` (specifications with acceptance criteria), `REVIEW.md`, `PROGRESS.md` and `notes.md`, following [`templates/`](../../templates/).

## Navigation

[Previous: Week 12 - Resource allocation engine](../../month-03-applied-engineering/week-12-resource-allocation-engine/README.md) | [Next: Week 14 - Concurrency](../week-14-concurrency/README.md) | [Phase overview](../README.md) | [Roadmap](../../ROADMAP.md)

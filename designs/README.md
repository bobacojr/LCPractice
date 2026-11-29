# System Designs and Architecture Decision Records

One-page system designs and ADRs for the Revision 3 career labs and Week 23 interview prep.

**How to use:** When you reach a scheduled week, copy [`../templates/system-design-adr.md`](../templates/system-design-adr.md) into this folder (for example `week-05-url-shortener.md`). Complete the design closed-book in ~45 minutes before reviewing alternatives. Do not scaffold future designs ahead of schedule.

## Scheduled design exercises

| Week | Exercise | Exit evidence | Status |
|---:|---|---|---|
| 05 | URL shortener (API, key generation, storage, constraints, one failure) | One-page design with alternatives; no implementation required | Scheduled |
| 07 | Task dependency scheduler (DAG validation, state, failure behavior) | Diagram, data model, two edge cases | Scheduled |
| 12 | Reservation or resource allocator (concurrency, cancellation, constraints) | Design note, state invariants, assessment log | Scheduled |
| 13 | Authenticated CRUD API (validation, error contracts, access checks, service boundaries) | API contract and authorization test cases (implement with capstone) | Scheduled |
| 17 | Capstone design (workload estimate, job API/schema, lifecycle, owner/tenant boundary) | Design note; invalid input and cross-owner access tests | Scheduled |
| 19 | Reliability design (DB/broker consistency gap, duplicate delivery, crash windows) | Failure matrix, idempotency test, documented residual risks | Scheduled |
| 20 | Observability and performance report (correlation IDs, latency, throughput, queue depth) | Benchmark report with workload, environment, baseline and limitations | Scheduled |
| 23 | Interview paper designs: URL shortener (revisit) and job processing system | Requirements, API, schema, diagram, bottlenecks, two failure scenarios | Scheduled |

Back to [README](../README.md) | [Roadmap](../ROADMAP.md) | [Progress](../PROGRESS.md)

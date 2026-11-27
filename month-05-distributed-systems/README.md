# Phase 5: Distributed systems (weeks 17-20)

**Focus:** One incremental job-processing capstone with deliberate failure tests.

**Minimum exit evidence:** End-to-end jobs, multiple instances/workers, duplicate/crash recovery, measurements.

## Weeks

| Week | Module | Status |
|---:|---|---|
| 17 | [Messaging and job lifecycle](week-17-messaging-and-job-lifecycle/README.md) | Outlined |
| 18 | [Scaling and load balancing](week-18-scaling-and-load-balancing/README.md) | Outlined |
| 19 | [Reliability and consistency](week-19-reliability-and-consistency/README.md) | Outlined |
| 20 | [Observability and performance](week-20-observability-and-performance/README.md) | Outlined |

## Capstone scope

Client -> reverse proxy -> API instances -> PostgreSQL (job state/results) and broker -> worker pool. Choose RabbitMQ **or** Redis Streams; do not implement both. Start with a single API and worker; scale locally only after the happy path works. Docker Compose is sufficient. React dashboard, replication experiments and transactional outbox are optional extensions.

**Failure drills:** duplicate message, worker crash, broker or database outage, queue saturation. Record expected behavior, observed behavior and mitigation. Avoid promising exactly-once delivery; design idempotent effects where required.

## Notes

- Weeks in this phase are outlines. They will be developed when you approach them, informed by your progress and gaps.

Back to [README](../README.md) | [Roadmap](../ROADMAP.md) | [Progress](../PROGRESS.md)

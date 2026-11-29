# Roadmap: 24 weeks (Revision 3)

Source of truth: [`resources/software_engineering_roadmap_v3.docx`](resources/software_engineering_roadmap_v3.docx) ("Six-month engineering study roadmap — Revision 3", incremental extension of `software_engineering_roadmap_revised.docx`). This file is a navigable Markdown transcription of its sequence, topics, career labs, competency checks and objectives. If the two ever disagree, the Revision 3 document wins; tell your mentor so this file can be corrected.

**Purpose:** develop independent programming, algorithmic problem-solving, backend systems, architecture and debugging; demonstrate correctness and trade-offs under realistic interview conditions.

**Status legend:** **Developed** = full module ready to study. **Outlined** = topics and assignments listed; details will be refined when you approach the week, based on demonstrated gaps.

## Commitment and guardrails

- Target **8 hours per week** (192 hours over 24 weeks). Use extra calendar time as buffer.
- Keep **Python for algorithm practice** by default unless you deliberately choose another familiar language (e.g., Java, TypeScript, C#); later choose project tools by need.
- Use a test framework, Git, a debugger and official documentation.
- **Baseline** (Week 0): solve an unseen Easy problem, attempt an unseen Medium, implement a tiny key-value store. Record time, hints and correctness *before* studying. Not pass/fail. Start from your current week; never redo completed work merely because Revision 3 exists. See [`week-00-baseline`](month-01-foundations/week-00-baseline/README.md).
- Weeks 1–8 emphasize algorithms; weeks 9–24 emphasize implementation and systems.
- **Career labs** (45–90 min when scheduled) replace optional LeetCode or stretch work, **not** rest time. If pressed, do two listed problems and the minimum project scope.
- **Independent competency checks** run every 4th week (Weeks 4, 8, 12, 16, 20, 24) within the existing weekly budget.

## Weekly cadence (roadmap default)

| Session | Time | Activity |
|---|---:|---|
| Mon | 60 min | Read concepts; trace an example or complete a short design exercise |
| Tue | 60 min | LeetCode: attempt first; analyze complexity |
| Thu | 60 min | LeetCode or structure implementation; include unseen/recall problems |
| Sat | 180 min | Open-ended exercise / project milestone; add tests |
| Sun | 120 min | Finish core scope, career lab or checkpoint; reattempt and review |

Week 1 uses a slightly adapted schedule (study Mon and Tue, LeetCode Thu and Sat). See its README.

## Phase 1: Foundations (weeks 1-4)

Folder: [`month-01-foundations/`](month-01-foundations/README.md)

| Wk | Module | Study | LeetCode | Build |
|---:|---|---|---|---|
| 01 | [Arrays and hashing](month-01-foundations/week-01-arrays-and-hashing/README.md) **(Developed)** | Big O, best/avg/worst, amortized cost; arrays and dynamic arrays; hash maps and sets; hashing, collisions, equality | 217, 1, 242, 49 | Resizable array, hash table (separate chaining OK), word-frequency CLI |
| 02 | [Searching and sequence patterns](month-01-foundations/week-02-searching-and-sequence-patterns/README.md) (Outlined) | Two pointers, sliding windows, prefix sums, binary search invariants; string building and equality | 125, 704, 3, 560 | Binary search from scratch; search/filter CLI over sorted numeric records |
| 03 | [Stacks, queues and linked lists](month-01-foundations/week-03-stacks-queues-and-linked-lists/README.md) (Outlined) | LIFO/FIFO, deques, singly/doubly linked lists, reference manipulation, monotonic stacks | 20, 206, 155, 739 | Stack and queue without built-ins; text editor core with insert, undo, redo |
| 04 | [Sorting and heaps](month-01-foundations/week-04-sorting-and-heaps/README.md) (Outlined) | Insertion, merge, quick sort; stability; binary heaps; comparators, priority queues | 21, 912, 347, 215 | Merge sort and binary min-heap; priority scheduler |

**Exit evidence (weeks 1-4):** dynamic array, hash table, stack, queue, heap; explain operation costs and pass core tests.

## Phase 2: Algorithms (weeks 5-8)

Folder: [`month-02-algorithms/`](month-02-algorithms/README.md)

| Wk | Module | Study | LeetCode | Build |
|---:|---|---|---|---|
| 05 | [Trees and recursion](month-02-algorithms/week-05-trees-and-recursion/README.md) | Recursion, base cases, call stack, binary trees, BST invariants, traversals | 104, 226, 98, 102 | In-memory file system (mkdir, create, list, path lookup, recursive size) |
| 06 | [Graphs and dependencies](month-02-algorithms/week-06-graphs-and-dependencies/README.md) | Adjacency lists, BFS, DFS, cycle detection, topological ordering | 200, 133, 207, 994 | Dependency resolver: valid order or cycle report |
| 07 | [Backtracking and greedy choices](month-02-algorithms/week-07-backtracking-and-greedy-choices/README.md) | Search trees, pruning, choose/explore/unchoose, intervals, greedy assumptions | 78, 46, 39, 55 | Small Sudoku/constraint solver (4x4, optionally 9x9) |
| 08 | [Dynamic programming and routes](month-02-algorithms/week-08-dynamic-programming-and-routes/README.md) | Overlapping subproblems, optimal substructure, memoization, tabulation, weighted routes | 70, 198, 322, 62 | Minimum-cost grid route optimizer (right/down) with route reconstruction |

**Exit evidence (weeks 5-8):** trace recursion, graph traversals and DP; solve at least one unseen related problem.

## Phase 3: Applied engineering (weeks 9-12)

Folder: [`month-03-applied-engineering/`](month-03-applied-engineering/README.md)

| Wk | Module | Study | LeetCode | Build |
|---:|---|---|---|---|
| 09 | [Code folding engine](month-03-applied-engineering/week-09-code-folding-engine/README.md) | Parsing, source offsets, nested ranges, immutable source vs derived view, state ownership | 71, 394, 20 (revisit) | Code-folding module for brace blocks; collapse/expand by offset; render visible source |
| 10 | [Diff engine](month-03-applied-engineering/week-10-diff-engine/README.md) | Common prefix/suffix, anchors, recursive decomposition, LCS, duplicate lines | 14, 1143, 392 | Line-based diff CLI (unchanged, deleted, added) |
| 11 | [In-memory database](month-03-applied-engineering/week-11-in-memory-database/README.md) | Entity modeling, key uniqueness, CRUD, indexes, invariants, TTL, time abstraction | 146, 380, 208 (optional) | Key-value engine: put/get/delete, optional TTL, prefix/secondary-index queries |
| 12 | [Resource allocation engine](month-03-applied-engineering/week-12-resource-allocation-engine/README.md) | Priority ordering, FIFO tie-breaking, partial allocation, cancellation, invariants | 56, 973, 295 (stretch) | In-memory allocator: submit/cancel, add capacity, fulfill by priority and arrival |

**Exit evidence (weeks 9-12):** working baseline for each project, edge tests, documented data model and complexity.

## Phase 4: Computer systems (weeks 13-16)

Folder: [`month-04-computer-systems/`](month-04-computer-systems/README.md)

| Wk | Module | Study | LeetCode | Build |
|---:|---|---|---|---|
| 13 | [Networking and HTTP](month-04-computer-systems/week-13-networking-and-http/README.md) | TCP vs UDP, sockets, framing, HTTP headers, status codes, timeouts | 443, 8 | Minimal TCP server answering limited HTTP/1.1 GET requests |
| 14 | [Concurrency](month-04-computer-systems/week-14-concurrency/README.md) | Threads, executors, locks, visibility, atomicity, races, deadlocks, bounded queues, backpressure | 1114, 1115 | Bounded concurrent task processor with worker pool and graceful shutdown |
| 15 | [Caching and eviction](month-04-computer-systems/week-15-caching-and-eviction/README.md) | LRU, TTL, memory bounds, cache-aside, invalidation, hit rate, stampedes | 146 (revisit), 460 (optional) | Redis-inspired bounded cache with LRU, TTL, hit/miss metrics |
| 16 | [Persistence and storage](month-04-computer-systems/week-16-persistence-and-storage/README.md) | Serialization, file I/O, append-only logs, recovery, fsync, B-tree concepts, durability | 981, 729 | Append-only log with replay on restart |

**Exit evidence (weeks 13-16):** local demos of networking, concurrency, eviction and restart recovery.

## Phase 5: Distributed systems (weeks 17-20)

Folder: [`month-05-distributed-systems/`](month-05-distributed-systems/README.md)

| Wk | Module | Study | LeetCode | Build (capstone milestone) |
|---:|---|---|---|---|
| 17 | [Messaging and job lifecycle](month-05-distributed-systems/week-17-messaging-and-job-lifecycle/README.md) | Queue semantics, acks, at-least-once delivery, retries, dead-letter queues, job state machine | 621, 933 | M1: job API and worker with PostgreSQL and a broker (RabbitMQ or Redis Streams) |
| 18 | [Scaling and load balancing](month-05-distributed-systems/week-18-scaling-and-load-balancing/README.md) | Stateless services, reverse proxies, horizontal scaling, connection pools, load tests | 239 (optional), 703 | M2: two API instances behind a reverse proxy, two workers, Docker Compose |
| 19 | [Reliability and consistency](month-05-distributed-systems/week-19-reliability-and-consistency/README.md) | Transactions, isolation, idempotency, retry/backoff, duplicate delivery, partial failure | 207 (revisit), 57 | M3: idempotency keys, retry limits, dead-letter handling, crash recovery |
| 20 | [Observability and performance](month-05-distributed-systems/week-20-observability-and-performance/README.md) | Structured logs, metrics, tracing basics, p50/p95/p99, throughput, queue depth | 155 (revisit), 424 | M4: correlation IDs, metrics, load generator, benchmark/failure report |

**Capstone scope:** Client -> reverse proxy -> API instances -> PostgreSQL (job state/results) and broker -> worker pool. Choose RabbitMQ **or** Redis Streams, not both. Start with a single API and worker; scale locally only after the happy path works. Docker Compose is sufficient. React dashboard, replication experiments and transactional outbox are optional extensions.

**Failure drills:** duplicate message, worker crash, broker or database outage, queue saturation. Record expected behavior, observed behavior and mitigation. Avoid promising exactly-once delivery; design idempotent effects where required.

**Exit evidence (weeks 17-20):** end-to-end jobs, multiple instances/workers, duplicate/crash recovery, measurements.

## Phase 6: Interview readiness (weeks 21-24)

Folder: [`month-06-advanced-application/`](month-06-advanced-application/README.md)

| Wk | Module | Study | LeetCode | Build / exercise |
|---:|---|---|---|---|
| 21 | [Unseen algorithm problems](month-06-advanced-application/week-21-unseen-algorithm-problems/README.md) | Mixed review under interview conditions | 33, 199, 139 | Two blind timed algorithm sessions |
| 22 | [Open-ended interview problems](month-06-advanced-application/week-22-open-ended-interview-problems/README.md) | Clarification, API design, incremental implementation, changing requirements | 981 (revisit), 394 (revisit) | Two 60-minute simulations (sparse timestamp/code matrix reconstruction; reservation calendar) |
| 23 | [System design interviews](month-06-advanced-application/week-23-system-design-interviews/README.md) | Requirements, capacity estimates, contracts, caching, queues, replication, partitioning, failure modes | 208, 210 | Paper designs: URL shortener; job processing system |
| 24 | [Final assessment and next steps](month-06-advanced-application/week-24-final-assessment/README.md) | Mixed retrieval, code review, independent debugging, retrospective | three unseen problems (1 Easy, 2 Medium) | Unseen Easy + 2 Mediums, one 60-min open-ended exercise, one 45-min system design mock |

**Exit evidence (weeks 21-24):** timed results, system diagrams, retrospective and targeted next plan.

**Final targets (aspirational, not guarantees):** solve familiar Easy problems independently; solve a meaningful share of unseen Mediums in 30-45 minutes; complete a scoped open-ended exercise in 60 minutes; explain and test your data model, complexity and failure modes.

## Project milestones and phase gates

Use one repository with separate modules (this one). Each project needs a README, requirements, tests and a brief trade-off note. Do not introduce a UI unless it helps your learning.

| Weeks | Deliverable | Minimum exit evidence |
|---|---|---|
| 1-4 | Core structures and CLI tools | Dynamic array, hash table, stack, queue, heap; explain operation costs; pass core tests |
| 5-8 | File system, dependency resolver, solver, route optimizer | Trace recursion, graph traversals and DP; solve at least one unseen related problem |
| 9-12 | Folding, diff, key-value store, resource allocator | Working baseline for each, edge tests, documented data model and complexity |
| 13-16 | HTTP, workers, cache, storage | Local demos of networking, concurrency, eviction and restart recovery |
| 17-20 | Distributed job-processing capstone | End-to-end jobs, multiple instances/workers, duplicate/crash recovery, measurements |
| 21-24 | Mock interview portfolio | Timed results, system diagrams, retrospective, targeted next plan |

## Career labs (Revision 3)

Scheduled supplements (45–90 min each), **not** extra hours. Core weekly assignments still come first; drop optional LeetCode or stretch work to make room. If core work is unfinished, defer the lab rather than rushing. Use local test data only.

### Weeks 1–12

| Week | Lab / exercise | Location | Exit evidence |
|---:|---|---|---|
| 1–2 | Baseline and retrieval: log an unseen Easy and Medium; reattempt a problem without notes | `month-01-foundations/week-00-baseline/` | Time, hints, correct tests, explanation of invariant |
| 3–4 | Debug an intentionally broken stack/queue or heap using breakpoints and a minimal reproducer; Week 4 checkpoint | [`labs/debugging/`](labs/debugging/README.md) & [`assessments/`](assessments/README.md) | Failing test before fix; root cause and passing test |
| 5 | 45-min design: URL shortener (API, key generation, storage, constraints, one failure) | [`designs/`](designs/README.md) | One-page design with alternatives; no implementation required |
| 7 | 45-min design: dependency scheduler (DAG validation, state, failure behavior) | [`designs/`](designs/README.md) | Diagram, data model, two edge cases |
| 8 | Checkpoint: unseen coding, explain graph/DP invariants; compare with baseline | [`assessments/`](assessments/README.md) | Record results and next weakest skill |
| 9 | Independent debugging: seeded code-folding or diff bug (without revealing the fix) | [`labs/debugging/`](labs/debugging/README.md) | Reproduce, locate, explain, fix and test |
| 11 | SQL lab: model orders, customers and jobs in PostgreSQL; constraints, joins, aggregates and pagination | [`labs/sql/`](labs/sql/README.md) | Schema migration or SQL script; reproducible queries and expected results |
| 12 | 45-min design: reservation or resource allocator (concurrency, cancellation, constraints); Checkpoint | [`designs/`](designs/README.md) & [`assessments/`](assessments/README.md) | Design note, state invariants and assessment log |

**Early career preparation:** Weeks 1–4: select interview language (Python by default), refresh résumé, write two factual project stories, capture baseline. Weeks 5–8: schedule one peer review or mock; keep a short list of target backend/full-stack roles. Weeks 9–12: begin selective applications and use feedback to prioritize gaps.

### Weeks 13–24

| Week | Lab / exercise | Location | Exit evidence |
|---:|---|---|---|
| 13 | Design a small authenticated CRUD API (validation, error contracts, access checks, service boundaries) | [`designs/`](designs/README.md) | API contract and authorization test cases (implement with capstone) |
| 15 | PostgreSQL performance: seed 100k rows (toward 1M if practical); compare `EXPLAIN (ANALYZE, BUFFERS)` before/after index | [`labs/sql/`](labs/sql/README.md) | Query, plans, elapsed time, rows scanned, index write/storage cost |
| 16 | Transactions: two sessions to observe a concurrency anomaly; fix with constraint, lock or isolation strategy; Checkpoint | [`labs/sql/`](labs/sql/README.md) & [`assessments/`](assessments/README.md) | Reproducible SQL, before/after behavior and trade-offs |
| 17 | Capstone design: estimate workload, job API/schema, lifecycle; validation and minimal owner/tenant access boundary | [`designs/`](designs/README.md) | Design note; invalid input and cross-owner access tests |
| 19 | Reliability design: DB/broker consistency gap, duplicate delivery and crash windows | [`designs/`](designs/README.md) | Failure matrix, idempotency test, documented residual risks |
| 20 | Observability: correlate request/job IDs, capture latency, throughput, queue depth and errors; repeatable load/failure tests; Checkpoint | [`designs/`](designs/README.md) & [`assessments/`](assessments/README.md) | Benchmark report with workload, environment, baseline and limitations |
| 21–22 | Human mock interview or peer review; diagnose a seeded unfamiliar bug, then a follow-up requirement change | [`labs/debugging/`](labs/debugging/README.md) & [`assessments/`](assessments/CHECKPOINTS.md) | Reviewer feedback, independent debugging evidence and next action |
| 23–24 | Two system designs; final blind assessment; revise résumé using actual results; plan next 4 weeks | [`designs/`](designs/README.md) & [`assessments/`](assessments/README.md) | Designs, measured competency record, capstone README |

**Application cadence:** Weeks 13–20: apply selectively as time allows; practice communicating trade-offs and project impact. Weeks 21–24: increase interview practice and applications according to feedback. If interviews arrive earlier, bring timed practice forward without restarting the curriculum.

## Independent competency checks (Revision 3)

Repeat at **Weeks 4, 8, 12, 16, 20 and 24** (60–90 min within existing weekly practice). Pair an unseen algorithm problem (30–45 min) with a rotating secondary skill (30–60 min): **Implementation**, **Debugging**, **SQL**, or **Design**. At Week 24, the final assessment replaces the rotation. Score before viewing solutions; seek external calibration (human reviewer or realistic mock) at least once in months 2–3 and again before Week 24. Track in [`assessments/CHECKPOINTS.md`](assessments/CHECKPOINTS.md).

## Optional specialization after week 24

Choose by interest: backend (Go, Java, C# or TypeScript); systems (C, C++ or Rust); data engineering (Python and SQL); full-stack (TypeScript and a backend language). These are examples, not prerequisites. Keep algorithm practice in one familiar language and evaluate trade-offs when selecting project tools.

## Notes on this transcription

- LeetCode labels: E = Easy, M = Medium, H = Hard. "Revisit" = repeat from memory. "Stretch"/"optional" = skip if core work needs more time.
- Direct LeetCode links are added to a week only when that week is developed, so you never rely on an unverified link.
- The roadmap's "choose structures by required operations" reference table is intentionally **not** reproduced here: it would pre-answer the data-structure selection exercises. Your mentor will introduce it at a point where it will not spoil an exercise.

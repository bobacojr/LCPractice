# Roadmap: 24 weeks

Source of truth: [`resources/software_engineering_roadmap_revised.docx`](resources/software_engineering_roadmap_revised.docx) ("Six-month engineering study roadmap"). This file is a navigable Markdown transcription of its sequence, topics and objectives. If the two ever disagree, the document wins; tell your mentor so this file can be corrected.

**Purpose:** develop the ability to take unfamiliar requirements, model the problem, select appropriate data structures and algorithms, implement independently, and explain correctness and trade-offs.

**Status legend:** **Developed** = full module ready to study. **Outlined** = topics and assignments listed; details will be refined when you approach the week, based on demonstrated gaps.

## Commitment and guardrails

- Target **8 hours per week** (192 hours over 24 weeks). Use extra calendar time as buffer.
- Choose **one familiar language for weeks 1-8** (for example Python, Java, TypeScript or C#). Later, choose tools by project needs.
- Use a test framework, Git, a debugger and official documentation.
- **Baseline** (Week 0): solve an unfamiliar easy problem, attempt a medium, implement a tiny key-value store. Record time, hints and correctness *before* studying. Not pass/fail. See [`week-00-baseline`](month-01-foundations/week-00-baseline/README.md).
- Early weeks emphasize algorithms (about 40% of time); later weeks emphasize projects (about 60%).
- If time is limited: do the first two listed problems and the minimum project scope; stretch tasks are optional.

## Weekly cadence (roadmap default)

| Session | Time | Activity |
|---|---:|---|
| Mon | 60 min | Read concepts; work a small example on paper |
| Tue | 60 min | LeetCode: attempt first; analyze complexity |
| Thu | 60 min | LeetCode or structure implementation |
| Sat | 180 min | Open-ended exercise / project milestone; add tests |
| Sun | 120 min | Finish core scope, reattempt an older problem, write review |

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

## Optional specialization after week 24

Choose by interest: backend (Go, Java, C# or TypeScript); systems (C, C++ or Rust); data engineering (Python and SQL); full-stack (TypeScript and a backend language). These are examples, not prerequisites. Keep algorithm practice in one familiar language and evaluate trade-offs when selecting project tools.

## Notes on this transcription

- LeetCode labels: E = Easy, M = Medium, H = Hard. "Revisit" = repeat from memory. "Stretch"/"optional" = skip if core work needs more time.
- Direct LeetCode links are added to a week only when that week is developed, so you never rely on an unverified link.
- The roadmap's "choose structures by required operations" reference table is intentionally **not** reproduced here: it would pre-answer the data-structure selection exercises. Your mentor will introduce it at a point where it will not spoil an exercise.

<!--
TEMPLATE: SQL lab record (learner-owned).
Copy to labs/sql/<week-NN-slug>/NOTES.md.
Record schema choices, queries, execution plans or concurrency observations, and trade-offs.
The AI will not write your SQL queries or schemas.
-->

# SQL Lab: [Topic]

| | |
|---|---|
| **Week** | [NN] |
| **Date** | [YYYY-MM-DD] |
| **Engine / version** | [e.g. PostgreSQL 16] |
| **Time spent (min)** | [ ] (target: 45-90 min) |
| **Hints used** | [0 / H1-H4] |

## 1. Objective and dataset

- **Goal:** [Schema modeling / query plan analysis / transaction isolation]
- **Data volume & seed notes:** [Local test data only]
- **Files in this lab folder:** [e.g. `schema.sql`, `queries.sql`]

## 2. Schema, constraints, and invariants

- Tables, primary/foreign keys, uniqueness/check constraints, and why each exists:

## 3. Queries and observed results

| Query | Purpose | Expected behavior | Observed behavior |
|---|---|---|---|
| Q1 | | | |

## 4. Performance / execution plan comparison *(for indexing labs)*

- **Baseline (`EXPLAIN (ANALYZE, BUFFERS)`):**
  - Plan type, rows scanned, buffers, elapsed time:
- **Index or query change:**
- **After change (`EXPLAIN (ANALYZE, BUFFERS)`):**
  - Plan type, rows scanned, buffers, elapsed time:
- **Write and storage trade-offs of the index:**

## 5. Concurrency / isolation observation *(for transaction labs)*

- **Isolation level tested:**
- **Session A / Session B interleaving:**
- **Anomaly observed:**
- **Mitigation chosen (constraint, lock, or isolation level) and trade-offs:**

## 6. Reflection and lessons learned

- **Self-score (0-4):** [ ]
- **What surprised me:**
- **Lessons learned:**
- **Next action / gap:**

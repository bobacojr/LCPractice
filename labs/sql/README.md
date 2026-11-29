# SQL Labs (PostgreSQL)

Scheduled Revision 3 SQL labs. Each lab takes 45–90 minutes within the existing 8-hour/week budget (replacing optional LeetCode or stretch work, not rest time). Use local test data only.

**How to use:** When you reach a scheduled week, create a subfolder (for example `week-11-relational-modeling/`) and copy [`../../templates/sql-lab.md`](../../templates/sql-lab.md) into it as `NOTES.md`. Do not scaffold future SQL scripts or schemas ahead of time.

## Scheduled SQL labs

| Week | Lab | Exit evidence | Status |
|---:|---|---|---|
| 11 | Model orders, customers and jobs in PostgreSQL; constraints, joins, aggregates and pagination | Schema migration or SQL script; reproducible queries and expected results | Scheduled |
| 15 | PostgreSQL performance: seed 100k rows (scale toward 1M if practical); compare `EXPLAIN (ANALYZE, BUFFERS)` before/after a suitable index | Query, plans, elapsed time, rows scanned, and index write/storage cost | Scheduled |
| 16 | Transactions: use two sessions to observe a concurrency anomaly; fix with an appropriate constraint, lock or isolation strategy | Reproducible SQL, before/after behavior, and trade-offs | Scheduled |

Back to [README](../../README.md) | [Roadmap](../../ROADMAP.md) | [Progress](../../PROGRESS.md)

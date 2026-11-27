# Baseline Assignment

Three tasks. Work independently with a timer. See the [rules](README.md#rules-for-the-baseline).

## Task A: Unfamiliar Easy problem (30 minutes)

Pick **one** Easy problem you have **not** solved before. Suggested, because it is not part of the 24-week curriculum:

- **121. Best Time to Buy and Sell Stock** (Easy): <https://leetcode.com/problems/best-time-to-buy-and-sell-stock/>

You may substitute any other unfamiliar Easy problem that does not appear in [`ROADMAP.md`](../../ROADMAP.md). Record which problem you chose.

> Both suggested links were verified by loading the pages (title and number matched) on 2026-11-27. If a link ever breaks, search the problem number on leetcode.com.

Record: clarifying questions you asked yourself, your reasoning, complexity, time, whether it passed all tests.

## Task B: Attempt a Medium problem (45 minutes)

Pick **one** Medium problem you have not solved before. Suggested:

- **238. Product of Array Except Self** (Medium): <https://leetcode.com/problems/product-of-array-except-self/>

Same substitution rule as Task A. This is an *attempt*: it is fine to not finish. Record how far you got, what you would try next, and what you did not understand.

## Task C: Tiny key-value store (45 minutes)

### Problem statement
Build a small **in-memory key-value store**.

### Required behavior
Keys and values are strings. The store supports:

| Operation | Behavior |
|---|---|
| `set(key, value)` | Stores the value under the key. Overwrites any existing value |
| `get(key)` | Returns the value for the key |
| `delete(key)` | Removes the key |
| `count()` | Returns the number of keys currently stored |

### Constraints
- Use any data structures from your language's standard library.
- Decide, and document in `RESULTS.md`, what happens when you `get` or `delete` a key that does not exist. Handle it consistently.
- Write your own tests. The mentor will not write them.

### Acceptance criteria (your tests should cover these)
| ID | Scenario | Expected |
|---|---|---|
| KV-01 | New store | `count()` is 0 |
| KV-02 | `set` then `get` | Returns the stored value |
| KV-03 | `set` the same key twice | `get` returns the latest value; `count()` still counts the key once |
| KV-04 | `get` a key never set | Handled according to your documented policy, with no crash |
| KV-05 | `delete` an existing key | `get` no longer returns it; `count()` decreases |
| KV-06 | `delete` a missing key | Handled according to your documented policy; `count()` unchanged |
| KV-07 | Empty-string key and empty-string value | Behaves like any other key/value |
| KV-08 | `set` after `delete` of the same key | Works; `count()` correct |

### After finishing
Write one paragraph: which data structure did you use, why, and what is the time complexity of each operation? Do not look anything up first.

# Assignment: Dynamic Array

**Type:** Data structure implementation | **Week:** 1 | **Suggested time:** ~90 min for the implementation, tests and notes (record the actual time; take longer if you need it) | **Language:** your choice (recorded in `../../notes.md`)

> This is a specification. It defines **what** must exist, not **how** to build it. Do not ask the AI to implement it or write its tests. You may ask for hints via the [hint ladder](../../../../LEARNING_RULES.md#hint-ladder) after a genuine attempt.

**Your work goes beside this file** (for example in `src/` and `tests/` subfolders you create after choosing a language). Fill in [`NOTES.md`](NOTES.md) as you work.

## 1. Problem statement

Implement a **resizable array**: a sequence of values that grows automatically as elements are appended, backed by a fixed-length block of storage that you manage yourself. It must keep track of how many elements it logically holds (its *size*) separately from how many slots it has allocated (its *capacity*).

## 2. Learning objective

- Understand, by building it, how a dynamic array works beneath the convenient abstraction your language provides.
- Reason precisely about size versus capacity, resizing cost, and amortized complexity.
- Practice choosing, documenting and applying a consistent error-handling policy.
- Practice designing tests from requirements and edge cases.

## 3. Required behavior

- Begins with an **initial capacity of four**.
- **Automatically increases capacity** when an append would otherwise exceed it.
- **Preserves insertion order.**
- **Preserves existing elements** when resizing.
- Supports **indexed access and modification.**
- Supports **removal at an arbitrary valid index.**
- **Handles invalid indices consistently.**
- **Distinguishes logical size from allocated capacity.**

## 4. Supported operations

Use your language's naming conventions (for example `snake_case`) but keep the semantics.

| Operation | Result | Contract |
|---|---|---|
| `append(value)` | nothing | Adds `value` after the last element. Grows capacity first if the array is full. `size` increases by 1. |
| `get(index)` | the value at `index` | Valid only if `0 <= index < size()`. |
| `set(index, value)` | nothing | Replaces the value at `index`. Valid only if `0 <= index < size()`. `size` and `capacity` are unchanged. |
| `removeAt(index)` | the removed value | Valid only if `0 <= index < size()`. Removes the element at `index`; every later element moves one position earlier, preserving order. `size` decreases by 1. In the baseline version, `capacity` does not change. |
| `size()` | integer | The number of elements logically stored. |
| `capacity()` | integer | The number of slots currently allocated in the backing storage. |
| `isEmpty()` | boolean | `true` exactly when `size()` is 0. |

## 5. Constraints

- **Backing storage must not be an existing dynamically resizable collection.** You may not use a built-in list, vector, `ArrayList`, slice-that-grows, or similar as the storage underneath your array. The backing storage must be a **fixed-length block** that you allocate at a specific length and never grow in place. When more room is needed, **you** must obtain a new block and move the elements.
- **Language note on "fixed-length".**
  - Languages with true fixed-length arrays (for example Java, C#, Go arrays, C, C++, Rust): use one.
  - Languages without them (for example Python, JavaScript, TypeScript): you may allocate a pre-sized list/array of the required length and then **only read and write existing indices**. Never call `append`, `extend`, `insert`, `pop`, `remove`, `push`, `splice` or similar on it, and never grow it through concatenation or slicing. If you are unsure whether a construct would break the rule, ask your mentor.
- The **initial capacity is exactly 4** when the array is created.
- **Growth policy is your design decision.** Decide how much capacity to add when the array is full. Record the policy and your justification in `NOTES.md`. `capacity()` must never be less than `size()`.
- **Complexity expectations:**
  - `get`, `set`, `size`, `capacity`, `isEmpty`: constant time.
  - `append`: amortized constant time.
  - `removeAt`: linear time in the worst case is acceptable.
- **Element type:** start with integers (or your language's simplest value type). Generic/any-type support is an optional extension.
- **Moving elements:** in your first version, write the element copying and shifting yourself with explicit loops. You may compare against built-in bulk-copy utilities afterwards as an experiment.
- **Invalid indices:** choose **one** error-handling policy (for example raise/throw an error, or return an explicit failure value) and apply it **consistently** to `get`, `set` and `removeAt`. A rejected operation must leave the array completely unchanged. Document the policy in `NOTES.md`.

## 6. Example inputs and outputs

These show behavior, not method. `contents` below is just notation for the logical sequence, not an operation.

```
a = new dynamic array
a.size()          -> 0
a.capacity()      -> 4
a.isEmpty()       -> true

a.append(10)
a.append(20)
a.append(30)
a.size()          -> 3
a.capacity()      -> 4
a.get(1)          -> 20

a.set(1, 25)
a.get(1)          -> 25

a.append(40)
a.size()          -> 4
a.capacity()      -> 4        # full, but no growth yet

a.append(50)                   # exceeds the initial capacity
a.size()          -> 5
a.capacity()      -> a value greater than 4 (the exact value depends on your growth policy)
contents          -> [10, 25, 30, 40, 50]

a.removeAt(1)     -> 25
contents          -> [10, 30, 40, 50]
a.size()          -> 4

a.removeAt(3)     -> 50        # the last element
contents          -> [10, 30, 40]

a.get(3)          -> invalid-index outcome (size is 3, even if capacity is larger)
a.get(-1)         -> invalid-index outcome
a.get(100)        -> invalid-index outcome
a.size()          -> 3         # unchanged by rejected operations
```

## 7. Acceptance criteria

Your **own** tests must demonstrate every row. The expected-behavior column states *what must be true*; *how* you test it is your decision.

| ID | Scenario | Expected behavior |
|---|---|---|
| DA-01 | Empty initialization | `size()` is 0, `capacity()` is 4, `isEmpty()` is true |
| DA-02 | Append a single element | `size()` is 1, `isEmpty()` is false, `get(0)` returns the value, capacity is still 4 |
| DA-03 | Append exactly up to the initial capacity (4 elements) | `size()` is 4, `capacity()` is 4, all four values readable in insertion order |
| DA-04 | Append one element beyond the initial capacity (the 5th) | `size()` is 5, `capacity()` is greater than 4, all five values readable in insertion order |
| DA-05 | Append many elements (at least 1,000), forcing several resizes | `size()` equals the number appended; every value is correct and in order; `capacity() >= size()` holds after every append; capacity never decreases |
| DA-06 | Append duplicate values | Duplicates are kept as separate elements, in order |
| DA-07 | Read every valid index | `get` returns the expected value and does not change the array |
| DA-08 | Update elements (first, middle, last) | `set` replaces only the targeted element; `size`, `capacity` and all other elements unchanged |
| DA-09 | Remove from the middle | Returns the removed value; later elements shift earlier with order preserved; `size()` decreases by 1; `capacity()` unchanged |
| DA-10 | Remove the first element and the last element | Same guarantees as DA-09 |
| DA-11 | Remove until empty | `size()` is 0 and `isEmpty()` is true; the array can then be appended to again |
| DA-12 | Remove, then append | The new value lands at the end; no stale value is ever readable; no growth occurs if capacity allows |
| DA-13 | Negative index with `get`, `set` and `removeAt` | Rejected according to your policy, identically for all three |
| DA-14 | Index equal to `size()` (just past the last element) with `get`, `set`, `removeAt` | Rejected according to your policy |
| DA-15 | Index at least `size()` but below `capacity()` (an allocated but unused slot) | Rejected: allocated space is not part of the logical array |
| DA-16 | Index far beyond `capacity()` | Rejected according to your policy |
| DA-17 | `get(0)`, `set(0, x)` and `removeAt(0)` on an empty array | Rejected according to your policy |
| DA-18 | Any rejected operation | `size()`, `capacity()` and every element are unchanged afterwards |
| DA-19 | Interleave appends, sets and removals across multiple resizes | Final contents equal the sequence you expect from tracking the operations by hand |
| DA-20 | Grow, then remove many elements | `size()` falls; `capacity()` does not (baseline behavior), demonstrating the distinction |

## 8. Edge cases to consider

Think these through in your design notes before you code. Several map to acceptance criteria above.

- What exactly separates a valid index from an invalid one, when the backing storage may be larger than the number of elements?
- If you use a placeholder value to mark unused slots, can a legitimate stored value be confused with it?
- After `removeAt` on the last element, what does the backing storage still hold in that slot? Could it matter in your language (for example references to objects, memory)?
- What does removing the *first* element of a large array cost? How would you convey that cost to a caller?
- What if an append triggers growth immediately after a series of removals?
- Can capacity computation overflow for very large arrays in your language?

## 9. Optional extensions

1. **Automatic shrinking.** Choose a policy that frees space after many removals *without* repeatedly resizing under alternating appends and removals (revisit checkpoint CP-10).
2. **`insertAt(index, value)`** with the same index rules and a stated complexity.
3. **Generic element type.**
4. **Language-idiomatic iteration.**
5. **Empirical growth-policy comparison:** instrument the number of element copies and compare two growth policies for many appends.
6. **Benchmark** against your language's built-in dynamic array. Observe where individual appends are slow and where average cost is flat.
7. **`reserve(n)`** and **`trimToSize()`** style operations, and their effect on `capacity()`.

## 10. Definition of done

- [ ] All acceptance criteria (DA-01 to DA-20) demonstrated by **your own** automated tests.
- [ ] [`NOTES.md`](NOTES.md) completed: design decisions (growth policy, error policy), complexity table, trade-offs, bugs found, reflection.
- [ ] You can explain **why** your growth policy gives amortized constant-time appends, and what would happen with a different policy.
- [ ] You can state how your design would change for (a) a workload dominated by random reads and (b) a workload with frequent removals near the front.
- [ ] Hours, hints and your mastery score recorded in [`../../PROGRESS.md`](../../PROGRESS.md).

> **Spoiler gates reminder:** Open Data Structures 2.1 (ArrayStack) and similar sources contain full implementations. Read them only **after** your own first attempt. See [`../../STUDY.md`](../../STUDY.md).

# Assignment: Hash Table

**Type:** Data structure implementation | **Week:** 1 | **Suggested time:** ~2 hours for the implementation, tests and notes (record the actual time; take longer if you need it) | **Language:** your choice (recorded in `../../notes.md`)

> This is a specification. It defines **what** must exist, not **how** to build it. Do not ask the AI to implement it or write its tests. You may ask for hints via the [hint ladder](../../../../LEARNING_RULES.md#hint-ladder) after a genuine attempt.

**Your work goes beside this file** (for example in `src/` and `tests/` subfolders you create after choosing a language). Fill in [`NOTES.md`](NOTES.md) as you work.

## 1. Problem statement

Implement a **basic hash table** that stores integer values under string keys, without using any existing hash map, dictionary or set to hold the data. It must handle keys that hash to the same position, and it must grow itself when it becomes too full.

## 2. Learning objective

- Understand, by building it, how a key becomes a location, how collisions are handled and why resizing is necessary.
- Reason about load factor, expected versus worst-case cost, and amortized resizing cost.
- Practice designing a hash function, a consistent missing-key policy, and tests that force *rare* situations (collisions, resizing) to happen deterministically.

## 3. Required behavior

- Initially supports **string keys** and **integer values**.
- Supports **inserting** key-value pairs and **retrieving** by key.
- **Updates** an existing entry without increasing the logical size.
- Handles **missing keys consistently**.
- Handles **hash collisions**.
- **Resizes** when an appropriate load-factor threshold is reached.
- **Preserves all entries** during resizing.

## 4. Supported operations

Use your language's naming conventions but keep the semantics.

| Operation | Result | Contract |
|---|---|---|
| `put(key, value)` | nothing | If `key` is absent, adds the pair and `size` increases by 1. If present, replaces its value and `size` is unchanged. May trigger a resize. |
| `get(key)` | the stored value | If `key` is absent, behaves according to your documented missing-key policy (see constraints). |
| `remove(key)` | per your policy | Removes the entry for `key` if present and decreases `size` by 1. If absent, behaves according to your documented missing-key policy and changes nothing. The caller must be able to tell whether anything was actually removed. |
| `containsKey(key)` | boolean | `true` exactly when `key` is currently stored. |
| `size()` | integer | The number of distinct keys currently stored. |
| `bucketCount()` | integer | **Diagnostic, required so your tests can observe resizing.** The number of buckets currently allocated. |

Optional diagnostic: `loadFactor()`.

## 5. Constraints

- **No built-in hash-based container may hold or look up the data**, anywhere in your implementation: no dictionary, map, `HashMap`, `Dictionary`, `unordered_map`, set, object-used-as-a-map, or similar.
- **Your top-level bucket storage must be a fixed-length block** that you allocate and manage yourself, with the same rule as the dynamic-array assignment (see its language note). When you resize, **you** allocate a new block and move the entries.
- **Chain representation is your design decision.** Built-in lists and arrays are permitted *inside* a bucket; you may also build nodes yourself or reuse your own dynamic array. Whatever you choose, be ready to defend it.
- **Collision resolution:** use **separate chaining** for this assignment. (Open addressing is an optional extension.)
- **Write your own hash function** that turns a string key into an integer, and your own mapping from that integer to a bucket index. Do **not** call your language's built-in string or object hash function (for example `hash()`, `hashCode()`, `GetHashCode()`, `std::hash`).
- **Key equality** is exact, case-sensitive string equality. The empty string is a valid key.
- **Values** are integers, including zero, negative values and large values.
- **Missing-key policy:** choose **one** policy and apply it consistently to `get` and `remove`. Document it in `NOTES.md`. Whatever you choose, a caller must be able to distinguish "missing" from **every** valid integer value, including 0 and negative numbers.
- **Initial bucket count:** your choice, but small enough that a resize occurs in a test with a modest number of entries (for example 16 or fewer buckets). Document it.
- **Resize policy:** you choose the load-factor threshold and how the bucket count grows. Document both and justify them in `NOTES.md`. After every operation, your documented load-factor invariant must hold.
- **Complexity expectations:**
  - `put`, `get`, `remove`, `containsKey`: *expected* constant time given a reasonable hash function. Worst case linear is acceptable.
  - `size`, `bucketCount`: constant time.
  - Resizing must be amortized so that a long sequence of insertions is not quadratic.

## 6. Example inputs and outputs

```
t = new hash table
t.size()                -> 0
t.containsKey("a")      -> false
t.get("a")              -> missing-key outcome (per your policy)

t.put("apple", 3)
t.put("banana", 7)
t.size()                -> 2
t.get("apple")          -> 3
t.get("banana")         -> 7
t.containsKey("apple")  -> true

t.put("apple", 10)      # update
t.size()                -> 2
t.get("apple")          -> 10

t.put("zero", 0)
t.get("zero")           -> 0         # a stored 0 is not "missing"
t.put("neg", -5)
t.get("neg")            -> -5

t.remove("banana")      -> "removed" outcome (per your policy)
t.containsKey("banana") -> false
t.size()                -> 3
t.get("banana")         -> missing-key outcome
t.remove("banana")      -> missing-key outcome; size stays 3

t.put("", 42)           # empty string is a valid key
t.get("")               -> 42
t.get("Apple")          -> missing-key outcome   # case-sensitive; "apple" is stored, "Apple" is not
```

**Collision scenario (described, because it depends on your hash function):** using your own hash function and bucket count, arrange for three different keys to land in the **same bucket**. After inserting all three: `size()` is 3, each key is retrievable with its own value, removing the *middle* one of the chain leaves the other two retrievable, and a fourth key that is *not* stored but would hash to that same bucket is reported missing.

**Resizing scenario:** insert 100 distinct keys (for example `"key0"` through `"key99"` with values `0` through `99`). Then `size()` is 100, `bucketCount()` is greater than its initial value, and every key returns its own value.

## 7. Acceptance criteria

Your **own** tests must demonstrate every row. The expected-behavior column states *what must be true*; *how* you test it (including how you force collisions) is your decision.

| ID | Scenario | Expected behavior |
|---|---|---|
| HT-01 | Empty initialization | `size()` is 0; `containsKey` is false for any key; `get` and `remove` report missing per your policy |
| HT-02 | Insert and retrieve a single entry | `get` returns the value; `size()` is 1; `containsKey` is true |
| HT-03 | Insert and retrieve several distinct keys | Every key returns its own value; `size()` equals the number of distinct keys |
| HT-04 | Update an existing key | `get` returns the new value; `size()` unchanged |
| HT-05 | `get` of a missing key | Reports missing per your policy; table unchanged |
| HT-06 | Values of 0 and negative numbers | Retrievable and distinguishable from "missing" |
| HT-07 | Unusual keys: empty string, keys differing only in case, a key that is a prefix of another, keys with spaces, punctuation and non-ASCII characters | Each is stored and retrieved independently and exactly; none causes an error |
| HT-08 | Remove an existing key | `containsKey` becomes false; `get` reports missing; `size()` decreases by 1; all other entries unaffected |
| HT-09 | Remove a missing key | Reports missing per your policy; `size()` and all entries unchanged |
| HT-10 | Insert a key again after removing it | Works; `size()` and value are correct |
| HT-11 | Deliberately colliding keys (at least three keys *known* to share a bucket, not by luck) | All three retrievable with correct values; `size()` is 3 |
| HT-12 | Update a key inside a collision bucket (test the first, a middle and the last position) | Only that value changes; `size()` unchanged; the other keys intact |
| HT-13 | `get`/`containsKey` for an absent key whose bucket is occupied | Reports missing (no false positive) |
| HT-14 | Remove one entry from a collision bucket (test the first, a middle and the last position) | The removed key is gone; the remaining keys in that bucket are still retrievable; `size()` correct |
| HT-15 | Insert enough keys to cross your load-factor threshold | `bucketCount()` becomes larger than its initial value; the resize does not change `size()` |
| HT-16 | Retrieve all earlier entries after one resize | Every previously inserted key still returns its correct value |
| HT-17 | Insert at least 1,000 distinct keys (several resizes) | `size()` correct; every key retrievable with the correct value |
| HT-18 | Update, remove and insert after resizing | All behave as before the resize |
| HT-19 | Keys that collided before a resize | Remain retrievable afterwards, whether or not they still collide |
| HT-20 | Load-factor invariant | After every `put`, `size() / bucketCount()` respects your documented threshold |
| HT-21 | `put` on an existing key | Never changes `size()` and never triggers a resize |
| HT-22 | A mixed sequence of puts, updates and removes | Final `size()` and every key's value match what you derive by tracking the sequence by hand |

## 8. Edge cases to consider

Think these through in your design notes before you code.

- **How is the integer from your hash function turned into a bucket index?** What happens if that integer is negative, or larger than the number of buckets by a huge factor, or if arithmetic overflows in your language?
- **How will you make collisions happen on purpose in a test**, without relying on luck? What does that tell you about how your tests should interact with your hash function?
- **When do you check the load factor:** before inserting a new key, or after? What exactly does your invariant promise?
- What happens when removal empties a bucket entirely? When it removes the only entry of a chain?
- What if *every* key lands in one bucket? What is the cost of each operation? Does resizing help?
- Why must an update not count as a new entry, and where could that go wrong in your resize check?
- What if a key is very long? Does your hash function still use all of it?
- What is the smallest bucket count your design supports, and is it valid?

## 9. Optional extensions

1. **Generic keys and values** with caller-supplied hash and equality functions.
2. **Shrinking** the table after many removals (consider the same thrashing concern as shrinking a dynamic array).
3. **Open addressing** (for example linear probing) as an alternative to chaining. Compare lookup and **removal**; what makes removal difficult?
4. **Iteration** over keys, values or entries, with a documented ordering policy.
5. **Instrumentation:** longest chain, average chain length, number of resizes. Use it to examine how well your hash function distributes a realistic set of keys (for example a list of English words).
6. **Compare two hash functions that you design** by measuring collisions on the same key set.
7. **Differential testing:** drive your table and your language's built-in map with the same random sequence of operations and compare their observable behavior.
8. **Benchmark** against the built-in map for increasing sizes; relate the results to the word-frequency project's extension.
9. Make `put` and `remove` return the previous value.

## 10. Definition of done

- [ ] All acceptance criteria (HT-01 to HT-22) demonstrated by **your own** automated tests.
- [ ] [`NOTES.md`](NOTES.md) completed: hash function, missing-key policy, initial bucket count, load-factor threshold and growth policy (with reasons), complexity table, trade-offs, bugs found, reflection.
- [ ] You can explain **why** lookup is expected O(1), **when** it degrades, and **what** a resize costs.
- [ ] You can state how your design would change to support integer keys, or to optimize for read-heavy versus write-heavy workloads.
- [ ] Hours, hints and your mastery score recorded in [`../../PROGRESS.md`](../../PROGRESS.md).

> **Spoiler gates reminder:** Open Data Structures 5.1 and 5.3.3 and Princeton's `SeparateChainingHashST.java` contain full implementations or a string-hash technique. Read them only **after** your own first attempt, or after consciously deciding to take a hint. See [`../../STUDY.md`](../../STUDY.md).

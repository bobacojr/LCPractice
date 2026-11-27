# Week 1 Review

> **No answers are provided, by design.** Write your answers directly in this file. When you finish, bring them to your mentor: you will be questioned on them, and mastery scores in [`PROGRESS.md`](PROGRESS.md) come from what you can demonstrate.

**Do this on Sunday (or later, if the week is carried over), after your implementations.**

## Rules

- **Part A is closed-book:** ~20 minutes, no notes, no resources, no AI, no looking at your code. Attempt **every** question. "I don't know" is a valid answer; guessing wildly is not useful. Mark your confidence honestly.
- **Parts B-G:** write your own reasoning first. You may then check official resources and annotate (do not erase your first answer).
- **Part H:** convert what you learned into gaps and next actions.
- Confidence key: **C** confident, **U** unsure, **L** lost.

---

## Part A: Independent recall (closed-book, ~20 min)

**A1.** Define Big O notation in one or two sentences, without using the word "fast".

Answer:

Confidence: [C / U / L]

**A2.** From memory, fill in the cost of each operation. Give best / average / worst where they differ, and mark amortized costs.

| Operation | Cost |
|---|---|
| Array: read by index | |
| Array: write by index | |
| Dynamic array: append (a single call, worst case) | |
| Dynamic array: append (amortized) | |
| Array: insert in the middle | |
| Array: remove at an index | |
| Hash table: get (expected) | |
| Hash table: get (worst case) | |
| Hash table: put (expected) | |
| Hash table: put that triggers a resize | |
| Hash table: remove (expected) | |
| Hash table: containsKey (expected) | |

Confidence: [C / U / L]

**A3.** State the invariant relating *size* and *capacity*. Which dynamic-array operations change each?

Answer:

Confidence: [C / U / L]

**A4.** Draw a separate-chaining hash table with 4 buckets holding six keys of your choice, where at least one bucket holds three keys. Then draw it after it resizes to 8 buckets.

Drawing / description:

Confidence: [C / U / L]

**A5.** List, in order, every step the table performs to answer `get("k")`.

Answer:

Confidence: [C / U / L]

**A6.** One sentence each: *amortized cost*, *load factor*, *collision*, *key equality*.

Answer:

Confidence: [C / U / L]

---

## Part B: Conceptual understanding

**B1.** Why is array indexing constant time?

**B2.** Why is inserting into the middle of an array linear time?

**B3.** Why can dynamic-array appending be amortized constant time even though a single append can take linear time?

**B4.** What is the difference between size and capacity? Describe a bug that would result from confusing them in your own implementation.

**B5.** How does a hash table locate an entry? Trace `get("k")` from the key to the value, naming each computation.

**B6.** How do hash collisions occur? Explain why they can never be completely eliminated.

**B7.** Name two ways collisions can be resolved. For each, describe what a lookup of an *absent* key does, and what removal involves.

**B8.** Why does load factor matter? What would happen to performance if a table never resized?

**B9.** Why does resizing a hash table require **redistributing** entries rather than copying each bucket as it is?

**B10.** When can hash-table lookup degrade to linear time? Give at least three distinct causes and say, for each, whether it is a flaw in the data structure, the hash function or the data.

**B11.** When might a linear scan be **preferable** to hashing? Give at least three concrete conditions.

**B12.** A teammate says, "Hash tables are O(1)." Write a precise, polite correction.

---

## Part C: Algorithm selection

For each scenario, describe the approach **in words**: what operations are required, which structure(s) you would use, the time and space cost, and what you rejected and why. **Do not write code.**

**C1.** Integers arrive one at a time as a stream. As each arrives, you must report whether it has appeared before. What operations does this require? What do you choose, and what is the cost after n items? What changes if memory is limited?

**C2.** You have a list of N usernames. Some differ only in capitalization (`"Alice"` and `"alice"` are the same person), but each person's original spelling must be preserved for display. What do you store, what do you hash, and how do you detect duplicates?

**C3.** Given two lists of IDs, produce the IDs that appear in both. Describe two different approaches and state when each one wins.

**C4.** Given a long string, find the first character that occurs exactly once. Describe the passes you make over the data, what you store, and the cost.

**C5.** Given an array of integers and a number k, decide whether any two *different positions* hold values that differ by exactly k. What do you need to be able to ask quickly? What are the edge cases?

---

## Part D: Data structure selection

For each scenario, choose a structure, justify it using the **operations and their costs**, and say what you are giving up.

**D1.** A chat server must check, for every login attempt, whether a username is taken. There are about 2 million usernames; new ones are added rarely; checks are constant.

**D2.** A small device has room for 64 entries and tracks about 20 sensor IDs. It looks one up once per minute.

**D3.** A game keeps a score per player. It must answer "what is player X's score?" instantly and also "who is currently in first place?". What does a hash table give you here, and what does it not give you?

**D4.** A spell checker holds 200,000 words. It must answer "is this word valid?" quickly, and also print all words in alphabetical order on demand. Which of those does hashing help with? What would you do about the other?

**D5.** An analytics job counts events per (user ID, calendar day) pair, where user IDs are strings. How do you model the key? What are the costs, and what could go wrong with your key design?

---

## Part E: Complexity of my own implementations

Fill in from your actual code, not from what you wish it were.

**Dynamic array**

| Operation | Time (best / avg / worst) | Space | Justification |
|---|---|---|---|
| `append` | | | |
| `get` | | | |
| `set` | | | |
| `removeAt` | | | |
| `size` / `capacity` / `isEmpty` | | | |

**Hash table**

| Operation | Time (best / avg / worst) | Space | Justification |
|---|---|---|---|
| `put` | | | |
| `get` | | | |
| `remove` | | | |
| `containsKey` | | | |
| resize | | | |

**Word-frequency analyzer** (N = total words, U = unique words)

| Step | Time | Space | Justification |
|---|---|---|---|
| Tokenizing | | | |
| Counting | | | |
| Sorting | | | |
| Whole program | | | |

**E1.** What is the memory overhead of your hash table compared with just storing the values in an array? Include the effect of your load factor.

---

## Part F: Engineering trade-offs

**F1.** Defend your dynamic-array growth policy. What is its worst-case wasted memory? What would you pick on a memory-constrained device, and why?

**F2.** Defend your load-factor threshold. What changes in speed and memory if you halve it? If you double it?

**F3.** Defend your chain representation. In what situation would a different one be better?

**F4.** What would you change about your hash function if the keys came from untrusted users?

**F5.** For the word-frequency analyzer, what would you change if the input were (a) 100 GB, (b) an endless stream of words, (c) only the top 10 words were needed?

**F6.** Which of your tests would catch a resize bug? Which would not? How do you know?

---

## Part G: Transfer to unfamiliar problems

**G1.** A shop records purchase events as (customerId, productId). For each customer you need to know quickly whether they have bought a given product before, and how many *distinct* products they have bought. Model the data, choose structures, and state the costs.

**G2.** You must support `insert(x)`, `delete(x)` and `contains(x)` for a set of integers. How does your choice change if the set holds at most 20 elements? 20 million? How would you decide where the crossover lies?

**G3.** In about 300 words, explain to a junior engineer why dictionary lookups are usually fast and when they are not.

**G4.** What three questions would you ask the person requesting a feature **before** deciding to build it on a hash table?

**G5.** How would you apply what you learned this week to a problem you face in your day job? Be specific: name the problem, the structure, and what you now understand about its costs that you did not before.

---

## Part H: Gaps and next actions

After checking your work, record what to do next. Copy gaps into [`PROGRESS.md`](PROGRESS.md) and the central [`PROGRESS.md`](../../PROGRESS.md).

| Concept | Score (0-4) | Evidence | Gap | Next action |
|---|---:|---|---|---|
| | | | | |

**Overall reflection:** What would I do differently next week?

**Mentor review date and notes:**

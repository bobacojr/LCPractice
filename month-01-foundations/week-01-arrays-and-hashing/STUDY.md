# Week 1 Study Guide

Covers **B. Curated study materials** and **C. Knowledge checkpoints**. Links and section names were checked against the live pages when this file was written. Lecture lengths are approximate (not machine-verified).

**Study budget:** 2 sessions x 60 min. The required material below totals ~2.5 hours; take the extra ~30 minutes from Saturday/Sunday flex time. Do not speed through to fit the clock.

## How to study

1. **Active, not passive.** Pause lectures to predict the next step. Work the paper exercises with a pencil.
2. **Answer the checkpoints from memory** *after* each session, in [`notes.md`](notes.md). Wrong answers are fine; they show where to look again.
3. **Mind the spoiler gates.** Items marked **[SPOILER GATE]** contain complete implementations of things you must build. Do not open them until you have made a genuine first attempt at the matching assignment (or have decided to take a hint).
4. Do not read anything beyond what is assigned. Resist the urge to hoard resources.

---

## Session 1: Big O and arrays (Monday, 60 min)

**Goal:** be able to analyze simple code in Big O, explain best/average/worst/amortized cost, and explain why arrays behave the way they do.

### Resources

| # | Resource | Author / institution | URL | Read / watch | Focus | Time | Status |
|---|---|---|---|---|---|---:|---|
| 1 | **Algorithms, 4th ed.: 1.4 Analysis of Algorithms** | Sedgewick and Wayne, Princeton | <https://algs4.cs.princeton.edu/14analysis/> | *Mathematical models* (tilde notation, order-of-growth classes); *Coping with dependence on inputs* (worst-case guarantees, randomized algorithms, **amortized analysis**); *Memory usage* (skim). Skim *Scientific method / Observations*; skip *Designing faster algorithms* and the exercises for now | What Big O/tilde notation says; how input and operation sequence affect cost; best/average/worst; amortized guarantee for a resizing array; what counts as space | 30 min | **Required** |
| 2 | **6.006 Lecture 2: Data Structures and Dynamic Arrays** (video) | Demaine, Ku, Solomon; MIT OCW (Spring 2020) | <https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/resources/lecture-2-data-structures-and-dynamic-arrays/> | Whole lecture. Notes (read after, or alongside): <https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/resources/mit6_006s20_lec2/> | Sequence interface; static (fixed-size) array vs linked list vs dynamic array; why indexing is constant time; cost of inserting/deleting in the middle; **amortized cost of appends** under resizing | ~50 min | **Required** |
| 3 | **6.006 Lecture 1: Algorithms and Computation** (video) | Demaine, Ku, Solomon; MIT OCW | <https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/resources/lecture-1-algorithms-and-computation/> | Whole lecture. Notes: <https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/resources/mit6_006s20_lec1/> | Why we count steps rather than seconds; the model of computation; asymptotic notation; what "efficient" means | ~50 min | Optional (watch if Big O still feels shaky after resource 1) |
| 4 | **Open Data Structures: 2.1 ArrayStack** (sections 2.1.1 *The Basics*, 2.1.2 *Growing and Shrinking*, 2.1.3 *Summary*) | Pat Morin | <https://opendatastructures.org/newhtml/ods/latex/arrays.html> | Only section 2.1 of chapter 2 | A rigorous second look at growing/shrinking and its amortized analysis | ~25 min | Optional. **[SPOILER GATE]**: includes implementation code. Read *after* your first dynamic-array attempt, as a comparison |

> **Language note:** MIT lectures use Python-flavored pseudocode; Princeton uses Java; Open Data Structures has Java, C++ and Python editions. The concepts transfer. You do not need to know those languages deeply.

### Paper exercise (15 min, inside the session; do not skip)

Take an empty array with an initial capacity of **4**, and append 17 values one at a time. Compare two growth policies on paper:

- **Policy 1:** when full, make room for 4 more slots.
- **Policy 2:** when full, make the capacity some constant multiple (you choose the multiple) of the current capacity.

Make a table with columns: append number, size, capacity, element copies caused by this append. Total the copies for each policy. Then extend your reasoning (without tabulating) to 1,000 appends.

You are not looking for a "right answer" yet; you are building the intuition behind checkpoint CP-08. Keep the table in `notes.md`.

### Knowledge checkpoints: Session 1

Answer from memory in [`notes.md`](notes.md). No answer key is provided. After attempting, bring your answers to your mentor for discussion.

- **CP-01.** In your own words, what does it mean to say an algorithm is O(n)? What does it *not* tell you? Can an O(n) algorithm ever be faster than an O(1) one? Explain with a concrete scenario.
- **CP-02.** A function loops over every element of an array of n items; for each element it loops over every *later* element and compares the pair. Derive the exact number of comparisons as a function of n, then its Big O. Show how you got it.
- **CP-03.** For searching an unsorted array of n items for a value, what are the best, average and worst cases? What must you *assume* about the input to claim an "average" case, and why is that harder to justify than a worst-case claim?
- **CP-04.** Does the input itself count toward an algorithm's space complexity? Why do people distinguish "auxiliary" space? Describe a situation in which two correct solutions to the same problem would differ in auxiliary space.
- **CP-05.** Why is array indexing constant time? What properties of memory layout does it rely on? How can arrays hold items of different sizes (for example strings) if indexing relies on a fixed stride?
- **CP-06.** Why is inserting into the middle of an array linear time? Describe exactly what happens to the other elements. How does removal at an index compare?
- **CP-07.** Define *size* and *capacity*. What invariant must always hold between them? Which operations change each?
- **CP-08.** Compare two growth policies: (a) add a constant number of slots each time the array is full; (b) scale the capacity by a constant factor each time it is full. Count total element copies after n appends under each. Which gives amortized O(1) appends, and why?
- **CP-09.** How does *amortized* cost differ from *average-case* cost? Why can a single append cost O(n) and still be amortized O(1)? What does the amortized guarantee promise, and what assumptions about the input does it **not** need?
- **CP-10.** *(Stretch; relevant to the shrinking extension.)* Suppose an array halves its capacity whenever its size drops to half of its capacity. Construct a sequence of appends and removals that makes this policy repeatedly expensive. What does this tell you about choosing shrink thresholds?

---

## Session 2: Hashing and collisions (Tuesday, 60 min)

**Goal:** be able to explain how a hash table finds an entry, why collisions are inevitable, how separate chaining resolves them, and why load factor and resizing matter.

### Resources

| # | Resource | Author / institution | URL | Read / watch | Focus | Time | Status |
|---|---|---|---|---|---|---:|---|
| 5 | **6.006 Lecture 4: Hashing** (video) | Demaine, Ku, Solomon; MIT OCW | <https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/resources/lecture-4-hashing/> | Whole lecture. Notes: <https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/resources/mit6_006s20_lec4/> | From direct-access arrays to hash functions; why collisions occur; chaining; expected vs worst-case cost; rebuilding as the table grows | ~50 min | **Required** |
| 6 | **Algorithms, 4th ed.: 3.4 Hash Tables** | Sedgewick and Wayne, Princeton | <https://algs4.cs.princeton.edu/34hash/> | **Prose only**: the introduction, *Hash functions*, *Assumption J* (uniform hashing), *Hashing with separate chaining*, *Proposition K* and *Property L*. **Do not open the linked `.java` listings yet** | The two-step lookup (hash, then search the chain); uniform hashing assumption; cost proportional to chain length (N/M) | ~20 min | **Required** (prose) |
| 7 | **VisuAlgo: Hash Table** | VisuAlgo (NUS) | <https://visualgo.net/en/hashtable> | Use the visualization to insert, search and remove keys with *separate chaining* | Watching collisions and chains form; watch what load factor does to chain length | ~10 min | Optional (recommended) |
| 8 | **Open Data Structures: 5.1 ChainedHashTable** (5.1 and 5.1.2 *Summary*; skip the *Multiplicative Hashing* proofs on a first pass) | Pat Morin | <https://opendatastructures.org/newhtml/ods/latex/hashing.html> | Only section 5.1 | Rigorous version of chaining, resizing and expected cost | ~25 min | Optional. **[SPOILER GATE]**: includes implementation code. Read *after* your first hash-table attempt |
| 9 | **Open Data Structures: 5.3 Hash Codes** (esp. 5.3.3 *Hash Codes for Arrays and Strings*) | Pat Morin | <https://opendatastructures.org/newhtml/ods/latex/hashing.html> | Only 5.3.3 | How to turn a string into an integer | ~15 min | Optional. **[SPOILER GATE]**: shows a string-hash technique. Read only after you have tried to design your own string hash function, or if you have been stuck for ~20 minutes |
| 10 | **Princeton `SeparateChainingHashST.java` and related listings** | Sedgewick and Wayne | linked from <https://algs4.cs.princeton.edu/34hash/> | Source listings | Comparing a reference implementation to yours | ~15 min | Optional. **[SPOILER GATE]**: a full implementation. Read only after your hash table passes your own tests |

### Paper exercise (15 min, inside the session; do not skip)

A toy table has **6 buckets** and uses this toy hash for a lowercase word:

> `h(word) = (position of first letter in the alphabet [a=1, b=2, ...] + length of word) mod 6`

1. Insert, in this order, into an empty table with separate chaining: `apple, avocado, banana, cherry, date, fig, grape, kiwi`. Draw the buckets.
2. Look up `date`. List every key you compared against it.
3. Look up `mango`. It is *not* in the table. What do you have to check before concluding it is missing?
4. Remove `banana`. Redraw the buckets.
5. Now replay the insertions from an empty 6-bucket table with a resize rule: after an insertion, if the load factor exceeds 0.75, double the bucket count to 12. Compute the load factor after each insertion. After which insertion does the resize happen? Redraw the table right after the resize, and describe what you had to recompute and why. Does the same `h` still work with 12 buckets?

Keep your drawing (a photo or ASCII) in `notes.md`.

### Knowledge checkpoints: Session 2

- **CP-11.** What is a hash function's contract with respect to equal keys? Is the converse (equal hash implies equal keys) required? Why does it matter if a key can be modified after it is stored?
- **CP-12.** Describe, step by step in your own words, how a hash table locates the entry for a key. Which step can cost more than O(1), and why?
- **CP-13.** Why must collisions occur? Use the pigeonhole principle. Then estimate: if you put 23 keys into 365 buckets using a perfectly random hash function, is a collision likely? What does that tell you about choosing the number of buckets?
- **CP-14.** What does a bucket hold under separate chaining? What is the cost of `get`, `put` and `remove` in terms of chain length? Under uniform hashing, what is the expected chain length in terms of the number of entries n and the number of buckets m?
- **CP-15.** Define *load factor*. What happens to expected lookup cost as it grows? What does keeping it low cost you? Why do implementations choose a threshold rather than letting it grow indefinitely?
- **CP-16.** When a table resizes, why can't you simply copy bucket *i* of the old array into bucket *i* of the new array? What must be recomputed, and why? What does one resize cost, and why can resizing still be amortized O(1) per insertion?
- **CP-17.** Describe an input (or a hash function) that makes lookups degrade to O(n). Is the weakness in the data structure, the hash function or the data? How could an adversary exploit predictable hashing?
- **CP-18.** Two keys have the same hash value. Are they equal? Suppose a type defines equality but its hash function ignores some of the fields that equality compares. What could go wrong at lookup? What if it is the reverse: equality ignores a field that the hash includes?
- **CP-19.** When might a linear scan beat a hash table? Consider the number of entries, the number of lookups, constant factors, memory use and whether ordered output is needed.
- **CP-20.** *(Stretch.)* Suppose that instead of chaining, a colliding entry were placed in another free slot of the same array. Without implementing it, reason about how lookup would have to work, and what makes **removal** tricky.

---

## Reading discipline

- If you finish early: stop. Use leftover time to re-answer a checkpoint you were unsure of.
- If a source is confusing: try the other primary source on the same topic first (Princeton vs MIT), then ask your mentor a *specific* question.
- When you take something from a spoiler-gated resource, write down what you learned and what you would do differently; then reimplement independently if you borrowed any idea.

## What comes later

MIT Lecture 3 (sets and sorting) and the sorting parts of Princeton chapter 2 are intentionally not assigned until weeks 2-4.

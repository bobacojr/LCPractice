# Week 1: Arrays and Hashing

**Phase:** 1 Foundations (weeks 1-4) | **Status:** Developed | **Budget:** ~8 hours (expect it to spill past one calendar week; that is fine)

> Start here. Everything you need this week is linked from this page. You should not need any extra planning.

## Before you begin (one-time, ~20 minutes)

- [x] Skim [`LEARNING_RULES.md`](../../LEARNING_RULES.md), especially the **hint ladder** and the **AI policy**.
- [x] Do the [Week 0 baseline](../week-00-baseline/README.md) (before studying; skip only if you consciously decide to, and note that in `notes.md`).
- [x] **Choose your language.** Record it, your test framework and your debugger in [`notes.md`](notes.md). Nothing is installed or scaffolded for you.
- [x] Turn off Cursor Tab / inline AI completion for exercise work.
- [x] Create a place for your code *beside* each spec (for example `implementations/dynamic-array/src/`). Do this only after choosing a language.

---

## A. Weekly overview

### Learning objectives

By the end of this week I can:

1. Explain what time and space complexity measure, and analyze simple loops and recursion-free code in Big O.
2. Distinguish best-case, average-case, worst-case and amortized cost, and say what each guarantee does and does not promise.
3. Explain why array indexing is constant time and why inserting or deleting in the middle is linear.
4. Implement a dynamic array with a clear distinction between size and capacity, and justify my growth policy.
5. Explain how a hash table maps a key to an entry, how collisions arise and are resolved, and what load factor and resizing do.
6. Implement a hash table with separate chaining, including resizing, and test collisions deliberately.
7. Recognize when hashing helps, when it degrades, and when a linear scan is better.
8. Apply these structures to unfamiliar problems, analyze the result, and explain the trade-offs.

### Topics covered

- **Complexity:** time complexity, space complexity, Big O notation, best/average/worst case, amortized complexity.
- **Arrays:** fixed-size arrays, dynamic arrays, size versus capacity, array resizing.
- **Hashing:** hash functions, hash tables, hash maps, hash sets, hash collisions, separate chaining, load factors, key equality, hash table resizing.

### Why these topics matter

Complexity analysis is the vocabulary for every performance decision later in the curriculum. Arrays and hash tables are the two most heavily used building blocks in real software; databases, caches, compilers and runtimes are built on them. Understanding their *internals* (resizing, collisions, load factor) is what lets you predict when "O(1)" is true and when it is not, which is exactly the judgment later weeks (caching in week 15, indexing in week 16) depend on.

### Prerequisite knowledge

- Basic programming in your chosen language: loops, functions, conditionals, arrays/lists, strings, writing and running simple tests.
- Comfort with basic algebra (sums, logarithms at a conceptual level).
- Nothing from earlier weeks. This is week 1 (the baseline is the only prior work).

### Estimated study time (~8 hours)

| Day       | Duration | Focus                                             | Details                                                                                   |
| --------- | -------: | ------------------------------------------------- | ----------------------------------------------------------------------------------------- |
| Monday    | 60 min   | Big O and arrays                                  | `STUDY.md` [Session 1](STUDY.md#session-1-big-o-and-arrays-monday-60-min)                 |
| Tuesday   | 60 min   | Arrays, hashing and collisions                    | `STUDY.md` [Session 2](STUDY.md#session-2-hashing-and-collisions-tuesday-60-min)          |
| Wednesday | Rest     | Optional recall                                   | Re-answer checkpoint questions you were unsure about, from memory (10-15 min)             |
| Thursday  | 60 min   | LeetCode practice                                 | Problems 217 and 1                                                                        |
| Friday    | Rest     | Optional review                                   | Review `notes.md`; sketch a hash table's structure from memory                            |
| Saturday  | 180 min  | Remaining LeetCode and implementations            | Problems 242 and 49; start the dynamic array                                              |
| Sunday    | 120 min  | Remaining implementations, project, weekly review | Finish the dynamic array and hash table; word-frequency project; [`REVIEW.md`](REVIEW.md) |

> **Honest budget check:** the assigned work totals roughly 9-10 hours if each item takes its suggested time (study ~2.5 h, LeetCode ~2 h, dynamic array ~1.5 h, hash table ~2 h, word frequency ~1 h, review ~0.5 h). **Do not rush to fit.** Record actual time and carry the rest into the next week. See [carry-forward priorities](#carry-forward-priorities).

### Weekly completion criteria

Week 1 is complete when **all** of these hold:

- [ ] All study checkpoints answered in `notes.md` (honest answers, even if wrong; they are for retrieval practice).
- [ ] LeetCode 217 and 1 solved **independently** (core); 242 and 49 attempted (49 may need hints; record them).
- [ ] Dynamic array: all acceptance criteria (`DA-xx`) demonstrated by **your own** tests.
- [ ] Hash table: all acceptance criteria (`HT-xx`) demonstrated by **your own** tests.
- [ ] Word-frequency analyzer passes all `WF-xx` acceptance examples.
- [ ] You can explain, without notes: why lookup is *expected* O(1), what resizing costs, and when a linear scan is better.
- [ ] `REVIEW.md` completed closed-book, and gaps recorded in [`PROGRESS.md`](PROGRESS.md).
- [ ] Most core tasks self-scored **3 or higher** (see the [rubric](../../LEARNING_RULES.md#4-mastery-rubric)). If not, use buffer time: do not advance yet.

---

## Contents

| File | Purpose |
|---|---|
| [`STUDY.md`](STUDY.md) | **B. Curated study materials** and **C. Knowledge checkpoints** |
| [`leetcode/README.md`](leetcode/README.md) | **D. LeetCode practice**: problems, reattempt schedule |
| [`implementations/dynamic-array/ASSIGNMENT.md`](implementations/dynamic-array/ASSIGNMENT.md) | **E.** Dynamic array specification |
| [`implementations/hash-table/ASSIGNMENT.md`](implementations/hash-table/ASSIGNMENT.md) | **E.** Hash table specification |
| [`projects/word-frequency/ASSIGNMENT.md`](projects/word-frequency/ASSIGNMENT.md) | **F.** Open-ended project: word-frequency analyzer |
| [`REVIEW.md`](REVIEW.md) | **G.** Weekly review |
| [`PROGRESS.md`](PROGRESS.md) | **H.** Progress tracking: checklist, hours, mastery, hints, gaps |
| [`notes.md`](notes.md) | Your notes, language decision, checkpoint answers |

## Suggested order of work

1. Study session 1 -> checkpoints CP-01 to CP-10 (answers in `notes.md`).
2. Study session 2 -> checkpoints CP-11 to CP-20.
3. LeetCode **217**, **1** (attempt first; analyze complexity; write reflections).
4. LeetCode **242**, **49**.
5. **Dynamic array**: design on paper first, then implement, then write *your own* tests.
6. **Hash table**: same sequence. Use the dynamic array only if you decide to (see its spec).
7. **Word-frequency analyzer.**
8. Reattempt 217 and 1 from memory (recommended Sunday).
9. **Weekly review** closed-book, then update `PROGRESS.md`.

## Ground rules this week

- **Attempt first.** For every problem and assignment, make a genuine attempt before using hints, solutions or AI help. Ask your mentor for help using the [hint ladder](../../LEARNING_RULES.md#hint-ladder).
- **Spoiler gates.** Some recommended readings contain full implementations of the things you must build. They are marked in `STUDY.md`. Read them **after** your first working attempt.
- **You write the tests.** The specs list *what* to demonstrate, not how.
- **Explain, don't just finish.** For each completed exercise, be ready to explain why it works and how you would adapt it if requirements changed.

## Carry-forward priorities

If time is short, in this order:

| Priority | Item | Why |
|---|---|---|
| **Core** | Study sessions 1 and 2, checkpoints | Everything else builds on this |
| **Core** | LeetCode 217, 1 | Roadmap minimum |
| **Core** | Dynamic array | Exit evidence for weeks 1-4 |
| **Core** | Hash table | Exit evidence for weeks 1-4 |
| **Core** | Weekly review (closed-book) | Retrieval practice |
| Should | LeetCode 242, 49 | Reinforce hashing patterns |
| Should | Word-frequency analyzer (minimum scope: the required behavior and WF-01 to WF-12; skip the extensions) | Applying the structures to a realistic task |
| Optional | Extensions in each assignment; VisuAlgo exploration | Stretch |

Anything not finished moves to Week 2's time and is recorded as **carried** in `PROGRESS.md`.

## Next

[Week 2: Searching and sequence patterns](../week-02-searching-and-sequence-patterns/README.md) (outlined; will be developed after Week 1 review).

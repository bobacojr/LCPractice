# Learning Rules

The operating manual for this repository. The AI-facing version lives in [`.cursor/rules/learning-mentor.mdc`](.cursor/rules/learning-mentor.mdc) and is applied automatically in every Cursor conversation.

## 1. Principles

1. **Learning over delivery.** This is not a production project. Speed is not a goal.
2. **You write the code.** Educational implementations, tests and solutions are yours.
3. **Depth over deadlines.** Time budgets are guidelines. Unfinished work carries forward; nothing is "failed" for taking longer.
4. **Completion is not mastery.** A passing test suite proves the code works. Mastery means you can implement, test, explain and adapt it. Scores reflect demonstrated understanding.
5. **Retrieval beats re-reading.** Recall from memory, reattempt old problems and explain concepts without notes.
6. **Language-independent curriculum.** You choose the language per phase or assignment. Nothing is installed or scaffolded until you choose.

## 2. Independent problem-solving protocol

(From the roadmap.) For every exercise:

1. **Clarify** inputs, outputs, constraints and edge cases.
2. **Model** entities, relationships and state.
3. **List operations** and the expected workload.
4. **Select structures** by operation costs.
5. **Trace** an example by hand and state invariants.
6. **Implement and test** independently.
7. **Analyze complexity**, then compare alternatives.

Suggested 90-minute session: 10 min clarify, 15 min design, 35 min implement, 15 min test, 15 min review.

If stuck: work a smaller example, consult official documentation, then ask for a conceptual hint only. Do not spend a session repeating a failed approach.

## 3. AI and documentation policy

| Phase | Allowed | Not allowed |
|---|---|---|
| **First attempt** | Official API documentation, a debugger, your own notes | AI help, solution videos, AI autocomplete/tab-completion, generated implementations |
| **After a genuine attempt** | Hints from the ladder below, AI tutoring/review, solution review if needed | Letting the AI write or fix your code |
| **After seeing a hint or solution** | Closing it and **reimplementing independently** from memory | Copying it |
| **Mock interviews** | Nothing | Outside references |

**Set-up reminder:** turn off Cursor Tab / inline AI completion while you work on exercises (Cursor Settings -> Tab). The repository cannot enforce this for you.

### Hint ladder

Always start at the lowest rung and move up only when you ask. Record the highest rung you used in your reflection and `PROGRESS.md`.

| Level | Name | What you get |
|---|---|---|
| H1 | Guiding question | A question that helps you re-examine the problem or your reasoning |
| H2 | Conceptual hint | The *idea or area* to consider, not the technique |
| H3 | Specific hint | The direction of an approach, with no code |
| H4 | Analogous example | A worked walkthrough of a *different* problem with the same shape |
| Solution | Reference solution | Only via an explicit override, after a documented attempt |

"Hints used" counts rungs climbed per problem (H2 = 2 hints, since you passed H1).

### Overrides

You may lift a restriction for one exercise, for example:

> Override the learning rules for the hash-table assignment: show me a reference implementation.

Overrides apply to that exercise only. Log them in the week's `PROGRESS.md` and reimplement the work independently afterwards. A mastery score of 1 ("Assisted") is the usual consequence.

### What the AI will and will not do

- **Will:** build scaffolding, link and explain resources, define requirements and acceptance criteria, ask you questions, give incremental hints, review your code in read-only mode, run mock interviews.
- **Will not (by default):** solve, refactor, fix, complete or test your assignments; reveal answers before you attempt; record completion or scores without evidence from you.
- **Will:** push back when your reasoning is wrong, and ask you to explain why a finished solution works and how you would adapt it.

## 4. Mastery rubric

| Score | Level | Definition |
|---:|---|---|
| 0 | Not started | No meaningful attempt |
| 1 | Assisted | Required substantial guidance or a solution |
| 2 | Developing | Understands the concept but requires minor assistance |
| 3 | Independent | Can implement, test and explain independently |
| 4 | Transferable | Can recognize and apply the concept to unfamiliar problems |

The roadmap's equivalent evidence guide: *1 = attempted, needed substantial hints or the solution; 2 = correct with minor hints/docs and can explain design; 3 = independent correct solution, tests edge cases, explains complexity; 4 = can solve a related unseen problem or adapt to changed requirements.*

Scores are **self-assessments**, not hiring predictions. For each item record: score, minutes, hint count, and one lesson.

**Advance** to the next week when the core acceptance tests pass and most core tasks score at least 3. Otherwise use buffer time. Do not rush.

## 5. Spaced review

Important concepts and problems are reviewed on a schedule. Each week's `PROGRESS.md` has a review queue.

| Review | When | What |
|---|---|---|
| Recall 1 | ~1 day after learning | Closed-book: re-answer the checkpoint questions you missed or hesitated on |
| Recall 2 | ~1 week after | Closed-book: explain the concept aloud or in writing; trace an example |
| Recall 3 | ~1 month after | Closed-book: explain and apply it to a new scenario |
| Problem reattempt 1 | 1-3 days after first solve (weak items) | Re-solve from memory, timed |
| Problem reattempt 2 | 1-2 weeks after | Re-solve from memory, timed |
| Problem reattempt 3 | ~1 month after (items scoring 2 or less) | Re-solve from memory |

Treat these as targets. Move them when life happens; do not skip the later ones.

Every 4th week (Weeks 4, 8, 12, 16, 20, 24), run an independent competency check (`assessments/CHECKPOINTS.md`) combining an unseen algorithm problem with a rotating secondary skill. Score before viewing solutions.

## 6. Time and carry-forward policy

- Target ~8 hours/week (192 hours over 24 weeks). Use calendar buffer rather than cramming.
- Record **actual** hours, not planned hours.
- Scheduled **career labs** (45–90 min; Revision 3) replace optional LeetCode or stretch work, not rest time. If core work is unfinished, defer the lab rather than rushing.
- If a week is not finished, carry the unfinished assignments into the next week's time. Mark them as *carried* in `PROGRESS.md`. Only carry critical gaps into buffer weeks; mark other postponed work explicitly.
- If time is short, the roadmap's guidance: do the first two listed problems and the minimum project scope; stretch tasks and optional extensions are skippable.

## 7. Repository conventions

- Markdown for notes and tracking; plain text, no tooling to maintain.
- Each week: `README.md` (start here) -> `STUDY.md` -> `leetcode/` -> `implementations/` -> `projects/` -> `REVIEW.md` -> `PROGRESS.md`.
- Specifications (`ASSIGNMENT.md`) are written by the mentor; your code, tests, design notes and reflections go **beside** them.
- Keep your code in a subfolder you create when you choose the language (for example `implementations/dynamic-array/src/`). Add language-specific files only then.
- Use Git. Commit your work in small steps with meaningful messages; it doubles as a record of your reasoning.
- Every project gets a README, requirements, tests and a brief trade-off note (the `NOTES.md` file in each assignment folder).

## 8. Choosing your language

Choose **one familiar language** for algorithm practice in weeks 1-8 (the roadmap suggests Python, Java, TypeScript or C#; others are fine). Later projects may use different languages if the learning objectives justify it.

Things worth considering when you choose:

- You can write and read it fluently without looking things up constantly.
- It has a test framework and a debugger you already know.
- LeetCode supports it.
- It lets you allocate a **fixed-length array** or equivalent block of storage (see the language note in the Week 1 implementation specs).

Record your choice in the Week 1 `notes.md`. The AI will not install anything or generate language-specific files for you.

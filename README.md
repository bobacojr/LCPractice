# Engineering Study

A six-month, independent software engineering curriculum. The repository **is** the learning environment: Markdown for materials and tracking, your own code for the work.

**Goal:** make independent problem-solving more intuitive through repeated study, implementation, application and retrieval. Not tied to any language, company or industry.

## Where do I start?

1. Skim [`LEARNING_RULES.md`](LEARNING_RULES.md) (10 minutes). It explains how the AI mentor behaves and how you should use hints.
2. Choose your primary programming language (see section 8 of the rules). Nothing is installed or scaffolded for you.
3. Do the baseline: [`month-01-foundations/week-00-baseline/`](month-01-foundations/week-00-baseline/README.md). Do it **before studying**.
4. Open [`month-01-foundations/week-01-arrays-and-hashing/README.md`](month-01-foundations/week-01-arrays-and-hashing/README.md) and follow the schedule.

## How this repository is organized

| Path | Purpose |
|---|---|
| [`ROADMAP.md`](ROADMAP.md) | The 24-week curriculum overview (source of truth: `resources/software_engineering_roadmap_v3.docx`, Revision 3) |
| [`PROGRESS.md`](PROGRESS.md) | Central tracker: hours, LeetCode stats, mastery, career labs, checkpoints, concepts to review, next actions |
| [`LEARNING_RULES.md`](LEARNING_RULES.md) | Study method, AI policy, hint ladder, mastery rubric, spaced review |
| [`.cursor/rules/learning-mentor.mdc`](.cursor/rules/learning-mentor.mdc) | Persistent AI rules (applied automatically in every Cursor chat) |
| [`resources/`](resources/) | Curated books, courses, documentation, and roadmap workbooks |
| [`templates/`](templates/) | Reusable templates for modules, assignments, reflections, reviews, designs, labs and checkpoints |
| [`designs/`](designs/README.md) | One-page system designs and architecture decision records (Revision 3 career labs & Week 23) |
| [`labs/`](labs/sql/README.md) | Scheduled [`labs/sql/`](labs/sql/README.md) and [`labs/debugging/`](labs/debugging/README.md) exercises (Revision 3) |
| [`assessments/`](assessments/README.md) | Baseline link, every-4th-week competency checkpoints, and external calibration log (Revision 3) |
| `month-0N-.../` | Six phases of four weeks each |

Each weekly module follows the same layout:

```
week-NN-topic/
├── README.md        start here: overview, schedule, completion criteria
├── STUDY.md         curated resources and knowledge checkpoints
├── leetcode/        problem index and one reflection file per problem
├── implementations/ data structure / algorithm assignments (specs + your work)
├── projects/        open-ended engineering projects (specs + your work)
├── REVIEW.md        end-of-week review questions
├── PROGRESS.md      checklist, hours, mastery, hints, gaps, next actions
└── notes.md         your notes and checkpoint answers
```

Only **Week 1** (plus the Week 0 baseline) is fully developed. Weeks 2-24 contain outlines taken from the roadmap and will be refined as you approach them, based on your demonstrated knowledge gaps.

## Curriculum at a glance

| Phase | Weeks | Focus |
|---|---|---|
| 1. [Foundations](month-01-foundations/README.md) | 1-4 | Complexity, core collections, data structures, sequence patterns |
| 2. [Algorithms](month-02-algorithms/README.md) | 5-8 | Trees, graphs, recursion, backtracking, greedy, dynamic programming |
| 3. [Applied engineering](month-03-applied-engineering/README.md) | 9-12 | Code folding, diff, storage modeling, matching/allocation engine |
| 4. [Computer systems](month-04-computer-systems/README.md) | 13-16 | Networking, concurrency, caching, durable storage |
| 5. [Distributed systems](month-05-distributed-systems/README.md) | 17-20 | One incremental job-processing capstone with deliberate failure tests |
| 6. [Advanced application](month-06-advanced-application/README.md) | 21-24 | Blind coding, open-ended implementation, system design, assessment |

## Working agreement

- You write the code. The AI scaffolds, explains, questions, hints incrementally and reviews read-only.
- Learning takes precedence over speed. Unfinished work carries forward.
- Scores reflect demonstrated understanding, not completion.

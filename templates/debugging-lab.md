<!--
TEMPLATE: Independent debugging exercise record (learner-owned).
Copy to labs/debugging/<week-NN-slug>/NOTES.md.
Follow: reproduce -> form hypotheses -> isolate root cause -> fix -> regression test.
Keep any separate solution notes out of sight until after your own fix.
-->

# Debugging Lab: [Defect Title]

| | |
|---|---|
| **Week** | [NN] |
| **Date** | [YYYY-MM-DD] |
| **Module / target** | [ ] |
| **Time spent (min)** | [ ] (target: 30-45 min) |
| **Hints used** | [0 / H1-H4] |

## 1. Observed symptom

- What failed, under what input or sequence of operations?

## 2. Minimal reproducer

- Failing test written **before** changing production code:
- Exact command / input that reproduces the failure reliably:

## 3. Hypotheses and investigation log

Record hypotheses in order before checking them. Note what breakpoints, logs, or state inspections ruled each one in or out.

| # | Hypothesis | Evidence checked | Result (confirmed / ruled out) |
|---|---|---|---|
| 1 | | | |
| 2 | | | |

## 4. Root cause

- Exact invariant violated and why the defect produced the symptom:

## 5. Fix and regression verification

- Summary of fix (and why it preserves surrounding invariants):
- Regression test added and verified passing:
- Existing test suite status after fix:

## 6. Reflection and lessons learned

- **Self-score (0-4):** [ ]
- **What slowed me down or misled me:**
- **Debugging habit to keep or change:**
- **Next action / gap:**

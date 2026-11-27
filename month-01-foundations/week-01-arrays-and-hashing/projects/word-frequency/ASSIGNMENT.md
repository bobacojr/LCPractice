# Project: Word Frequency Analyzer

**Type:** Open-ended engineering project | **Week:** 1 | **Suggested time:** ~60 min for the core scope (record the actual time) | **Language:** your choice (recorded in `../../notes.md`)

> This is a **specification of behavior**, not a design. **You** decide how to model the problem, which data structures and algorithms to use, how to tokenize, how to sort, how to organize the code, and how to test it. Do not ask the AI to make those decisions for you before you have attempted them. You may ask for hints via the [hint ladder](../../../../LEARNING_RULES.md#hint-ladder) after a genuine attempt.

**Your work goes beside this file.** Fill in [`NOTES.md`](NOTES.md) as you work; it doubles as the project's trade-off note.

## 1. Problem statement

Build a **command-line program** that reads a text file and reports how often each word occurs in it.

## 2. Learning objective

- Practice decomposing a small but under-specified problem: clarify, model, choose, implement, test.
- Practice **independently deciding** which data structure and algorithm fit the operations the problem needs, and justifying the choice with complexity analysis.
- Practice precise handling of text, ordering and deterministic output.
- Apply Week 1 concepts (hashing, complexity) to a realistic task.

## 3. Required behavior

The program:

1. Accepts a **file path** as its single command-line argument.
2. **Reads the file.**
3. Treats each maximal run of consecutive **ASCII letters** (`A`-`Z`, `a`-`z`) as one word.
4. **Normalizes** every word to lowercase.
5. Treats **every other character** (digits, whitespace, punctuation, underscores, hyphens, apostrophes, non-ASCII characters) as a **word separator**.
6. Counts the **total number of words** (repeats included).
7. Counts the **number of unique words**.
8. Counts the **occurrences of each individual word**.
9. Sorts the results by **descending frequency**; words with equal frequency are sorted **alphabetically** (ascending, plain character-by-character comparison; since normalized words contain only `a`-`z`, no locale is involved).
10. Produces **deterministic output**: the same file always produces byte-identical output, regardless of platform, locale or internal ordering of your data structures.
11. Handles a **missing file** and **empty input** gracefully.

## 4. Interface

### Invocation
```
<your program> <path-to-text-file>
```

### Standard output (success, exit code 0)
```
Total words: <N>
Unique words: <M>
<word>: <count>
<word>: <count>
...
```
- One line per unique word, in the sorted order from requirement 9.
- Lines end with a single line feed (`\n`), including the last line, on every platform (take care on Windows). No blank lines, no trailing spaces.
- If the file contains no words (empty file, or only separators), the output is exactly:
  ```
  Total words: 0
  Unique words: 0
  ```

### Errors
| Situation | Standard output | Standard error | Exit code |
|---|---|---|---:|
| File does not exist, is a directory, or cannot be read | nothing | a one-line human-readable message (wording is yours) | 1 |
| Missing argument, or more than one argument | nothing | a one-line usage message (wording is yours) | 2 |

## 5. Constraints

- **Standard-library collections are permitted.**
- You are free to choose any data structures and algorithms, including the sorting method, and the way you tokenize.
- You are free to organize the code however you like.
- Do not hard-code any of the sample outputs below.
- Do not modify the input file.

## 6. Questions you must answer for yourself (in `NOTES.md`)

You are *not* told how to answer these; reasoning about them is the exercise.

1. What are the operations this program must perform, and how often does each happen? (Define N = total words, U = unique words.)
2. Which data structure(s) did you choose to hold the counts, and why? What are the alternatives and their costs?
3. How do you break the text into words, and what happens at the very end of the input if the last word has no trailing separator?
4. How do you produce the required order? What is its time complexity in terms of U (and N, if relevant)?
5. What is the time and space complexity of the whole program in terms of N and U?
6. What happens with a file whose bytes are not valid text in your language's default encoding? What did you decide and why?
7. Where in your design could platform or locale differences leak into the output, and how did you prevent it?

## 7. Acceptance criteria with concrete examples

Each example gives the **exact contents** of the input file (a trailing newline after the text is assumed unless stated otherwise) and the **exact expected standard output**. Your own tests must demonstrate every row. How you run and compare is up to you.

### WF-01: Basic counting, case folding and tie-breaking

Input:
```
The cat and the hat. The cat sat!
```
Expected output (exit code 0):
```
Total words: 8
Unique words: 5
the: 3
cat: 2
and: 1
hat: 1
sat: 1
```

### WF-02: Apostrophes, hyphens and digits are separators

Input:
```
Don't stop-believing; STOP, 2 believe!
```
Expected output:
```
Total words: 6
Unique words: 5
stop: 2
believe: 1
believing: 1
don: 1
t: 1
```

### WF-03: Digits and underscores inside text split words

Input:
```
abc123def x_y snake_case
```
Expected output:
```
Total words: 6
Unique words: 6
abc: 1
case: 1
def: 1
snake: 1
x: 1
y: 1
```

### WF-04: Case-insensitive counting

Input:
```
Go go GO gO
```
Expected output:
```
Total words: 4
Unique words: 1
go: 4
```

### WF-05: Equal frequencies sort alphabetically, not by first appearance

Input:
```
zebra apple mango apple zebra kiwi
```
Expected output:
```
Total words: 6
Unique words: 4
apple: 2
zebra: 2
kiwi: 1
mango: 1
```

### WF-06: Mixed whitespace (carriage returns, tabs, blank lines)

Input bytes (shown with escapes): `a\r\nb\tA\n\n`

Expected output:
```
Total words: 3
Unique words: 2
a: 2
b: 1
```

### WF-07: No trailing newline; the last word still counts

Input (the file does **not** end with a newline):
```
end
```
Expected output:
```
Total words: 1
Unique words: 1
end: 1
```

### WF-08: Runs of separators

Input:
```
a--b...c
```
Expected output:
```
Total words: 3
Unique words: 3
a: 1
b: 1
c: 1
```

### WF-09: Non-ASCII characters are separators

Input:
```
café naïve
```
Expected output (`é` and `ï` are not ASCII letters):
```
Total words: 3
Unique words: 3
caf: 1
na: 1
ve: 1
```

### WF-10: Empty file (zero bytes)

Expected output (exit code 0):
```
Total words: 0
Unique words: 0
```

### WF-11: Only separators

Input:
```
123 !!! ---
```
Expected output:
```
Total words: 0
Unique words: 0
```

### WF-12: A longer example with several frequency groups

Input (one line):
```
It was the best of times, it was the worst of times, it was the age of wisdom, it was the age of foolishness
```
Expected output:
```
Total words: 24
Unique words: 10
it: 4
of: 4
the: 4
was: 4
age: 2
times: 2
best: 1
foolishness: 1
wisdom: 1
worst: 1
```

### WF-13 to WF-16: Errors and determinism

| ID | Scenario | Expected |
|---|---|---|
| WF-13 | Path to a file that does not exist | Nothing on stdout; one-line message on stderr; exit code 1 |
| WF-14 | Path that is a directory | Same as WF-13 |
| WF-15 | No arguments (and, separately, two arguments) | Nothing on stdout; one-line usage message on stderr; exit code 2 |
| WF-16 | Run the program twice on the same file | Byte-identical output both times |

**Summary of rows to cover with your tests:** WF-01 to WF-16.

## 8. Edge cases to consider

- Words at the very start and very end of the file.
- Very long words; very many distinct words; one word repeated many times.
- Files with only newlines.
- Windows (`\r\n`) versus Unix (`\n`) line endings in the *input*, and line endings in your *output*.
- Does your language's "is this a letter?" check mean ASCII letters only, or all Unicode letters? Which does this specification require?
- Is there any way your output order could change between runs or machines?

## 9. Optional extensions (progressively harder)

1. **Top-N:** accept an option such as `--top N` that prints only the first N word lines (the totals still describe the whole file). Decide and document what happens when N is larger than the number of unique words, and when N is not a positive integer.
2. **Stop words:** accept a file of words to ignore. Decide and document how the stop-word file itself is read, and whether ignored words count toward the totals (they should not for this specification).
3. **Multiple files:** analyze several files in one run and report aggregate results. Decide and document how a missing file among several is handled.
4. **Large files:** process a file **without loading the entire contents into memory**. Verify with an input larger than the memory you are willing to spend on it. What does your memory usage now depend on?
5. **Performance comparison:** replace the standard-library collection with **your own hash table** from this week (adapting as needed). Benchmark both on growing inputs. Report time and memory and explain the differences you observe.

## 10. Definition of done

- [ ] Core behavior implemented and WF-01 to WF-16 demonstrated by **your own** tests.
- [ ] [`NOTES.md`](NOTES.md) completed: model, data-structure choice with alternatives, tokenization approach, sorting approach, complexity analysis, trade-offs, answers to section 6.
- [ ] You can explain **why** your chosen structures fit the operations, and what would change if the input were 1,000 times larger.
- [ ] You can explain how you would adapt the program if requirements changed (for example, counting two-word phrases, or case-sensitive counting).
- [ ] Hours, hints and your mastery score recorded in [`../../PROGRESS.md`](../../PROGRESS.md).

# Checking saved rewrites

These development tools check Chinese and English text without editing it or calling a model. They are independently implemented in Python's standard library around Precision's [core rules](../skills/ste-precision/references/core-rules.md) and [S profile](../skills/ste-precision/references/short-manual.md). They are not copied or adapted from another project's checker.

Use Python 3.9+. Run the examples from the repository root. The tools stay in the development repository; normal skill installations do not run or copy them automatically.

## Check one output

```sh
python3 -B scripts/check_text.py /path/to/output.md \
  --source /path/to/source.md --language zh \
  --task "Rewrite in S for quick reference."
```

Use `--language en` for English, or omit it to choose the style rules sentence by sentence. `--format json` returns structured findings with the original text, rule, severity, and source/output locations. Without `--source`, only output checks run.

Useful options:

| Option | Purpose |
| --- | --- |
| `--protect 'deploy --dry-run'` | Require an exact literal from the source to remain in the output. Repeat for multiple literals. |
| `--skip-rule en-long-sentence` | Disable a style or comparison hint. Repeat for multiple rules. Integrity checks cannot be disabled. |
| `--text-type procedure` | Use the S profile's 20-word English suggestion rather than its 25-word descriptive suggestion. |
| `--zh-attention 90` | Set the Chinese attention threshold, measured as Han characters plus Latin/number tokens. This is a review prompt, not a writing limit. |

Neither spelling variants nor uncertainty words are automatically replaced. The tool reports a possible spelling change only for a small set of variants; retain the change if the task explicitly requests it.

## Read the results

| Severity | Meaning | Action |
| --- | --- | --- |
| `error` | Empty output or a missing/changed explicitly protected literal. | Supply the output or correct the literal requirement/result. |
| `review` | A quantity, negation, obligation, uncertainty, limit, or condition cue differs. | Compare the original, task and output. Equivalent wording or an allowed omission can explain it. |
| `advisory` | A possible readability issue, such as padding, indirect wording, a long sentence, repetition, or adjacent technical nouns. | Change it only when the result remains accurate and easier to read. |

Findings never produce a quality percentage. `checks_completed` means the program ran. Every source-based result still says `semantic_review: required`; no model or human review is implied. The JSON contains the source and output, so treat saved reports like the material they contain.

Exit codes: **0** means execution completed without integrity errors; review prompts and style suggestions may remain. **1** means an integrity error. **2** means invalid input, unreadable/missing files, or an incompatible comparison report. A missing batch output makes the run `incomplete`.

## Check a batch

[`evals/cases.json`](../evals/cases.json) contains six Chinese and six English cases. Each defines the task, complete source, necessary meaning, optional passages, and any exact literals. Source quotations must exist; optional passages cannot overlap required passages or contain protected literals. Necessary meaning remains a review checklist, not an exact-string answer key.

Place saved outputs in a directory as `<case-id>.md`, such as `zh-01.md` and `en-01.md`. Then run:

```sh
python3 -B scripts/check_batch.py --outputs /path/to/outputs --format json > /tmp/precision-current.json
```

The default catalog is resolved relative to the script. Use `--cases /path/to/cases.json` for another catalog. The batch checks every declared case; missing files, invalid UTF-8 and empty outputs cannot silently disappear from the result. Only declared output filenames are read.

To compare two output sets, save the first report outside the source tree and pass it with the second run:

```sh
python3 -B scripts/check_batch.py --outputs /path/to/new-outputs \
  --baseline /tmp/precision-previous.json --format json > /tmp/precision-current.json
```

Comparison requires the same checker version, settings, case IDs, sources, tasks and criteria. It lists introduced and resolved findings by case. Fewer findings do not prove a better rewrite: deleting a sentence can remove a style warning while losing necessary information.

## Try the included fixtures

```sh
python3 -B scripts/check_batch.py --outputs evals/fixtures/accepted
python3 -B scripts/check_batch.py --outputs evals/fixtures/mutated
python3 -B -m unittest discover -s tests -p test_checks.py -v
```

The first fixture set contains editorial examples of acceptable transformations, including equivalent units and optional-detail deletion. The second introduces errors in numbers, permissions, negation, uncertainty, commands or workflow dependencies. It intentionally exits **1** because protected commands were changed. These are tests of the checker, not fresh LLM outputs or model-quality benchmark results.

The `zh-06` mutation omits a necessary indexing step. The heuristic cues can miss this error. Its required-meaning checklist stays pending even when there are no findings; this tests that the program never mistakes silence for semantic approval.

## Review workflow and limits

An agent or reviewer should read the task and source, inspect the findings, then review the required-meaning checklist against the complete output. Record each item separately as retained, omitted, changed, or uncertain, with source/output evidence. The JSON reserves `reviewer`, `output_evidence`, and `notes` fields, plus a separate readability review. Save any completed review separately from the raw checker report. The current tools prepare this material; they do not execute or certify that review or turn edited review fields into a pass.

- Style checks are deliberately narrow. English noun grouping uses a small set of technical nouns, not a grammar parser. The tools do not enforce a controlled vocabulary or a minimum compression ratio.
- Quantity hints recognize decimal digits, basic Chinese integers, English numbers from zero to ninety-nine in quantity contexts, and selected time/storage units. Storage abbreviations distinguish `B` (bytes) from `b` (bits). The checks compare distinct normalized values, not which actor or condition each value belongs to. Swapped values can go undetected. Unsupported representations require review.
- Explicitly annotated optional passages are excluded from disappearance hints. The program never decides that a detail is optional merely because the output omitted it. A free-form task is retained for the reviewer, not automatically interpreted.
- The Markdown view preserves offsets and skips fenced/indented code, backtick spans, explicitly marked quote lines, link destinations, common paths/identifiers and selected HTML. It is not a full Markdown renderer. Quote continuations without `>` and unusual markup need inspection. Protected literals are checked against the raw text even when style checks skip it.
- Literal checks establish presence of the requested exact span, excluding matches inside larger ASCII identifiers. They cannot prove that a command has the right role or that a surrounding claim is correct. Include delimiters in a protected span when they must also remain unchanged.

Use these tools during development first. Adding them to every rewrite requires evidence that their suggestions help more than their false alarms distract.

# Validation

This page explains what the checks cover. First-time users can delegate the package check and installation to an agent; they do not need to study these details before using the skill. See the [installation steps](MAINTENANCE.md#install).

## Package and installation checks

Run these commands from the repository root with Python 3.9+:

```sh
python3 -B scripts/verify_package.py
python3 -B -m unittest discover -s tests -v
```

The verifier compares the exact file inventory and SHA-256 checksums with `export-manifest.json`. It detects missing, unexpected, or changed release files. Keep generated files and installed copies outside the source directory when running it.

The packaging and installation tests cover:

- Codex and Claude installation files, required resources, and invocation metadata.
- Refusal to overwrite an existing installation or use an unsafe symlink path.
- Manifest updates for changed, added, or removed files; exclusion of untracked files.
- Release inventory and agreement between the root and bundled licenses.

These checks test package integrity and installation preparation. They do not invoke a model or measure writing quality. See [Maintenance](MAINTENANCE.md) for intentional file changes and release checks.

## Writing-checker tests

The [development checkers](CHECKING.md) provide Chinese and English style suggestions, source-comparison hints, explicit-literal checks, and batch comparisons. Their regression tests cover supported quantity equivalence, protected Markdown/code, uncertainty and permission changes, optional-detail annotations, exact evidence locations, and missing or malformed inputs and reports.

The twelve bilingual cases include editorial acceptable outputs and deliberately mutated outputs. They test the checkers, not the skill's model performance. Some semantic errors can produce no heuristic finding; required-meaning reviews stay pending in every source-based report. The tools do not run an LLM judge or claim full semantic validation.

## Model-output evaluation

[Behavioral acceptance cases](../skills/ste-precision/tests/test-cases.md) describe expected behavior for content selection, conditions, permissions, source boundaries, and S/L modes. Versioned output records are stored alongside them. Their results apply to the recorded runs; the full case set has not been rerun for the current package.

The README examples illustrate the intended rewriting behavior. They are demonstrations, not evidence that the skill outperforms a well-written prompt.

[Rewrite comparisons](COMPARISONS.md) show selected Chinese and English excerpts from a plain-prompt comparison, with the method and limited observations.

When evaluating a change, check meaning and readability separately: an easy-to-scan answer can still omit a condition, and an accurate answer can still be unnecessarily long. Record the actual source and output before drawing a conclusion.

## Current limits

- Actual skill discovery, invocation, and fresh model execution in Codex CLI and Claude Code remain unverified for this package.
- Existing records do not establish reliability across models, languages, or domains, or a repeatable advantage over a plain prompt.
- The project has not established reading-time improvements or formal ASD-STE100 compliance.

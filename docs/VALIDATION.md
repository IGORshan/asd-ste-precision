# Package validation

## README examples

The English README demonstrates a KV cache explanation; the Chinese README demonstrates continuous batching. Both source answers and S rewrites were generated in the development conversation. They illustrate the intended behavior and are not independent benchmarks or installed-host tests. The README files link the technical references used for the explanations.

## Repository package 0.5.1-export.2 — 2026-11-29

This revision fixes the initial GitHub upload’s missing `.gitignore`, adds bilingual README documentation and MIT licensing, and provides manifest regeneration and maintenance instructions. Rewriting rules and historical outputs are unchanged.

Validation environment: Linux, Python 3.12.14, Git. Current checks cover:

- Exact release inventory and SHA-256 hashes, including `.gitignore` and both README files.
- The five existing installation checks plus seven release/manifest tests: current inventory, bundled license equality, edited/new files, missing tracked files, untracked-file exclusion, staged deletion, and symlink rejection.
- A clean Git archive with no `.git` directory, running the byte verifier and all 12 tests.
- Relative Markdown file links and the README examples at that revision: English used the historical F04 source/output from `skills/ste-precision/tests/forward-results.md`; Chinese used the RoomFlow A input/output from `skills/ste-precision/tests/forward-results-2026-11-25.md`. Both examples preserved the recorded source and output text (with Markdown quote formatting for sources); neither was a fresh model execution.

Run the commands in [Maintenance](MAINTENANCE.md) to reproduce the package checks. These checks do not establish model output quality or actual Codex/Claude host discovery. No fresh model runs or host-runtime compatibility tests were performed for this documentation/package revision.

## Historical export.1 validation — 2026-11-29

The following is the original export report. Its successful archive check predates the GitHub upload that omitted `.gitignore`; it must not be read as a successful check of that upload.

## Scope

These checks concern the portable export **0.5.1-export.1**. The original versioned reports under `skills/ste-precision/tests/` remain historical evidence. They are not reruns or cross-platform certification. No external account was modified and no model/API credentials were used for validation.

## Executed checks

| Check | Method | Result |
| --- | --- | --- |
| Source completeness | Read complete current source inventory; map every inner source file | All 14 inner-source files represented |
| Source preservation | SHA-256 mapping and exact comparison of intended changes | Nine source files unchanged; five explicitly adapted/anonymized |
| YAML syntax and constraints | Ruby 2.6.10 / Psych safe parsing of canonical SKILL.md and OpenAI metadata | Passed; name matches directory; description is a nonempty string within format limit; explicit-only policy retained |
| Generated host metadata | Safe-parse prepared Codex and Claude installation files | Passed; Claude adds a boolean explicit-only setting; Codex preserves its YAML policy |
| Install normal paths | Python 3.13.5, standard-library unittest in temporary projects | Codex and Claude file preparation passed; all resources copied |
| Preserve existing customization | Attempt a second installation after modifying destination content | Rejected; custom content unchanged |
| Missing dependency | Remove core-rules.md from a disposable source copy | Rejected before installation; missing resource identified |
| Redirected destination | Point a host directory at a symlink | Rejected; external directory untouched |
| Clean-directory execution | Copy only release files into an independent temporary directory; run documented test and install commands there | Passed without reading the original account snapshot |
| Source code syntax | Parse bundled Python scripts | Passed; no third-party Python dependencies |
| Local references | Resolve Markdown relative file links and configured icon paths | Passed; anchors/public network links were not used as evidence of runtime compatibility |
| Privacy review | Heuristic scan plus targeted inspection of every source text file and release docs | Private locators/account email removed; prose false positives adjudicated |
| SVG | Parse XML and inspect element/attribute types | Static paths only; no script/event handler/external reference |
| Final archive and manifest | Compare archived bytes and exact inventory against SHA-256 manifest | Passed; no duplicate paths or escaping archive entries |

The five automated installation tests can be rerun with:

```sh
python3 -B -m unittest discover -s tests -v
```

The release-byte check can be rerun with:

```sh
python3 -B scripts/verify_package.py
```

The byte verifier deliberately does not claim YAML, semantic or security validation. The YAML checks above were performed separately with a safe parser.

## Manual instruction walkthrough

The exporting assistant read the bundled rules and reviewed these examples in the current conversation. This is an in-context, criteria-aware demonstration, **not** a fresh independent model run or installed-target test.

**Normal request:** apply S to: “Only administrators can export records. Each export contains at most 500 records. Attachments are excluded. The download link expires 24 hours after generation. After expiry, an administrator must generate a new export.”

**Demonstration output:** “Only administrators can export records. Each export contains at most 500 records and excludes attachments. The download link expires 24 hours after generation; after expiry, an administrator must generate a new export.”

**Review:** preserves all five necessary relationships; keeps English; introduces no extra permission, limit or verification claim. It need not meet a compression quota.

**Missing-input request:** “Apply ASD-STE Precision S to rewrite the document I have not provided yet.”

**Demonstration output:** “Please provide the document you want rewritten.”

**Review:** asks for the actual missing material without fabricating a rewrite. The automated missing-file test separately verifies that the install helper refuses an incomplete source tree.

## Not executed

- Codex CLI and Claude Code discovery, UI invocation and fresh model outputs: executables were unavailable in this environment.
- Full T01–T47 behavior suite, independent generation/review, human preference ratings and cross-model comparisons.
- Tests against multiple Python versions or operating systems; executable tests used Python 3.13.5 on the current macOS host.
- Verification of external facts in historical examples, live network/tool integrations, performance/latency or formal ASD-STE100 vocabulary compliance.

Before marking a target `tested`, open a clean project in that actual host, invoke the installed skill on a normal and a missing-input case, record host/model versions and outputs, and review the relevant acceptance criteria. Do not upgrade the status from installation-file checks alone.

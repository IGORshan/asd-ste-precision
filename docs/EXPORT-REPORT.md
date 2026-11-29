# Export report

> Historical record for **0.5.1-export.1**. Its original no-license and pre-upload statements describe that snapshot. The current repository uses the [MIT License](../LICENSE); see [provenance](PROVENANCE.md) for export.2 changes. The later upload omitted `.gitignore`, so the original archive checks below did not establish the integrity of that GitHub upload.

Source: ASD-STE Precision **0.5.1**. Export: **0.5.1-export.1**. Date: **2026-11-29**.

## Decision

**Ready as a reviewed source package for repository upload by its owner.** All necessary rewriting instructions and local resources are bundled. No unresolved mandatory proprietary-tool adapter exists. Platform runtime support remains **structurally reviewed**, not runtime-tested; the distinction is intentional and visible in the README.

No open-source/reuse license has been chosen. The package can be prepared without choosing one; this export does not grant third-party reuse rights. See [License status](../LICENSE_STATUS.md).

## Resource disposition

| Source item | Decision | Reason |
| --- | --- | --- |
| Original inner SKILL.md | Include with one invocation sentence extended | Recognize explicit commands/manual application on target hosts while retaining rules |
| Four reference documents | Include unchanged | Core rules, S/L profiles and calibration examples are required |
| Acceptance tests and historical reports | Include; anonymize three reports | Preserve all source material and findings while removing private locators |
| Static SVG icon | Include unchanged | Source display resource; inspected for active/external content |
| Inner OpenAI metadata | Adapt | Remove legacy product identifiers; retain explicit-only policy and presentation |
| Outer forwarding skill and wrapper UI metadata | Exclude as redundant transport wrappers | Canonical source is directly discoverable after preparation |
| Account-plugin manifests | Exclude | Unneeded for local skill distribution; contain account-specific presentation/contact metadata |
| Referenced external standards/articles | Keep public links/context; do not bundle full external documents | Not required downloads for a normal supplied-text rewrite |
| Historical external input attachments | Not present in source; do not invent or retrieve them | Some historical trials are therefore not fully reproducible; ordinary skill operation is unaffected |
| New setup/check scripts, examples and repository docs | Include | Enable source review and repeatable installation preparation |

## Privacy and portability review

All source files were available as text, including SVG. The two account manifests were excluded, retaining the author name in public provenance and omitting the account email. Machine-specific paths and private storage identifiers in three historical reports were replaced with explicit anonymous descriptions. The original raw snapshot and raw audit reports are outside this package.

The heuristic scanner identified two false positives in unchanged rule prose: the ordinary word “genuinely” contains the detector's `genui` substring. These are not tool calls or UI bindings. No global suppression was introduced. Additional review covered private root paths and identifiers not recognized by the heuristic scanner. Remaining public article URLs and fictional example email addresses are intentional context, not credentials.

Source rules, acceptance conditions, calibrated examples, mode semantics and historical results were retained. The exact source-to-export mapping is in [source-file-map.json](source-file-map.json). No source Git history, caches, symlinks or account credentials are bundled.

## Validation and remaining limits

See [Validation](VALIDATION.md) for installation tests, YAML parsing, clean-directory checks, semantic review and unexecuted target tests. Source completeness and installation preparation are verified. Neither Codex CLI nor Claude Code was available for fresh target-runtime tests. No new model benchmark, full acceptance-suite execution, speed claim or official ASD-STE100 conformity claim is made.

## Delivery

The ZIP contains one repository folder. Extract it and place its contents at the intended repository root. The root README, canonical skill, setup/check scripts, examples and reports are already organized. No account setup or repository upload is part of this export.

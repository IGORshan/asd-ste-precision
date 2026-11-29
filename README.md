# ASD-STE Precision

**English** · [简体中文](README_zh_CN.md)

**Summarize and format text of any length, style or subject to help AI users grasp the main ideas and essential details faster.**

ASD-STE Precision is a set of writing instructions for AI assistants. It draws on selected principles from [ASD-STE100 Simplified Technical English](#where-asd-ste100-comes-from), a technical-writing standard developed for aircraft maintenance documentation. It aims to make everyday reading with AI easier by reducing repetition, lengthy introductions and awkward phrasing so the main points are easier to understand.

The skill gives the model rules for selecting content and expressing it clearly. These guide its analysis of the material and how it organizes the result. The model can omit optional details that the task does not need, while preserving the original meaning, essential information and necessary conditions.

The skill will continue to improve through feedback from actual use. Example-based calibration and testing will help refine what it keeps, what it leaves out and how clearly and faithfully it expresses the source.

[See an example](#a-before-and-after-example) · [Get started](#get-started) · [Where STE comes from](#where-asd-ste100-comes-from) · [License](#license)

## A before-and-after example

You ask the assistant to shorten this fictional product notice using `$ste-precision S`.

### Original

> The system will automatically make up to three further attempts if the first delivery attempt fails because of a timeout. Before every further attempt, the system waits for 4 seconds. Authorization failures do not cause automatic retries. If all automatic retries fail, the local copy is retained and the user is notified that they can submit the delivery again manually.

### Recorded output

> If the first delivery attempt fails because of a timeout, the system retries automatically up to three times. It waits 4 seconds before each retry. Authorization failures do not trigger automatic retries.
>
> If all automatic retries fail, the system retains the local copy and notifies the user that they can submit the delivery again manually.

### What the shorter version keeps

| Key condition | How it survives |
| --- | --- |
| Only a timeout triggers this retry path | The opening condition remains explicit. |
| Three retries is a maximum | “Up to three times” does not promise exactly three attempts. |
| The delay applies before every retry | The 4-second wait keeps its timing and scope. |
| Authorization failures are excluded | The exception stays visible. |
| Failure has two outcomes | The local copy is retained **and** the user is notified. |
| Manual resubmission is optional | “Can” remains permission, not an obligation. |

The change removes wordy phrasing and separates the final failure outcome for easy lookup. It does not remove a condition to achieve a target length.

This is an unchanged output from the [historical F04 execution record](skills/ste-precision/tests/forward-results.md#f04), not a new run or a guarantee of identical results. [More examples](examples/requests.md) cover state distinctions, source-only questions, and missing material.

## What you can ask it to do

| Your task | Intended result |
| --- | --- |
| “Make this product description easier to scan.” | A compact overview of its purpose, main capabilities and limits. |
| “Give me the key steps from this tutorial.” | A usable main workflow with its necessary prerequisites and checks. |
| “Rewrite this policy clearly.” | Clear wording that preserves permissions, exceptions and thresholds. |
| “Translate this into Chinese.” | Natural Chinese that preserves the required facts and relationships. |
| “According to this document, when can I retry?” | An answer to that question, with the relevant conditions. |

- **S / Short is the default:** select the necessary content, then make it concise and easy to consult.
- **L / Long:** allow useful additional explanation. It need not be longer than S.
- Ask explicitly to **keep every fact** when complete coverage matters. Otherwise, S may omit secondary detail that the task does not need.
- Rewriting keeps the source language unless you request another. A question follows the language rules for the current instruction.

The skill first identifies the task, selects the necessary facts and relationships, writes the result, then checks both support and coverage against the source. That review is a model instruction, not an independent fact-check. It does not require a fixed compression ratio and may leave already-clear text unchanged.

## Get started

Use a host that supports local skills, an existing project directory, and Python 3.9 or later for the installer. Download this repository or clone it:

```sh
git clone https://github.com/IGORshan/asd-ste-precision.git
cd asd-ste-precision
```

Run the commands below from this repository's root. Replace the example project path with your own.

### Codex

```sh
python3 -B scripts/prepare_install.py --platform codex --project "/absolute/path/to/your-project"
```

This copies the complete skill into your project's `.agents/skills/ste-precision/`. Open that project in Codex and explicitly invoke:

```text
$ste-precision S
Rewrite this notice:
Only administrators can export records. Each export contains at most 500 records.
Attachments are excluded. The download link expires 24 hours after generation.
After expiry, an administrator must generate a new export.
```

### Claude Code

```sh
python3 -B scripts/prepare_install.py --platform claude --project "/absolute/path/to/your-project"
```

This copies the skill into `.claude/skills/ste-precision/` and adds Claude's explicit-invocation setting. Open that project in Claude Code and use:

```text
/ste-precision L
Explain this notice using only the supplied material:
Drafts remain editable after submission, but edits do not change the submitted copy.
A reviewer must return the submission before its author can replace that copy.
```

The installer prepares files; confirm discovery and invocation in your actual host. It refuses to overwrite an existing installation. See [updating and removing an installation](docs/MAINTENANCE.md#update-an-installed-copy) for a backup-first procedure.

### Other assistants

Give a file-capable assistant the complete [skill directory](skills/ste-precision/) and explicitly ask it to apply `SKILL.md` and its applicable references. For plain chat, supply those files through the host's attachment or context mechanism. Loading `SKILL.md` alone is insufficient: the shared rules and selected S/L profile are also needed. Automatic discovery depends on the host.

## Where ASD-STE100 comes from

**ASD-STE100 Simplified Technical English is a technical-writing standard built around controlled English.** It grew out of the need to make aircraft maintenance instructions understandable to readers with different English-language backgrounds. Its first release appeared in 1986 as AECMA Simplified English. It is maintained by the ASD Simplified Technical English Maintenance Group (STEMG). See the [official history and explanation](https://www.asd-ste100.org/about_STE.html) and [maintenance group](https://www.asd-ste100.org/ASD_STEMG.html).

The standard combines **writing rules and a controlled dictionary** to reduce ambiguity in wording and sentence structure. This project borrows selected principles—clear actions, consistent terms, natural short sentences, and explicit conditions—and adapts them to AI-assisted rewriting, including Chinese.

ASD-STE Precision is an independent project. It does not implement the full standard or its dictionary, certify compliance, or make Chinese output “ASD-STE100 compliant.” The standard's name explains the inspiration; the bundled skill rules define this project's behavior.

## Verification and limits

Skill rules: **0.5.1** · Repository package: **0.5.1-export.2**.

Installation-file tests and historical example outputs are available. Actual discovery and fresh model execution in Codex CLI and Claude Code remain unverified for this package. Historical results do not establish reliability across models, languages or domains. Review outputs before relying on them where an omitted condition could matter.

To check an untouched checkout or extracted source package:

```sh
python3 -B scripts/verify_package.py
python3 -B -m unittest discover -s tests -v
```

The first command checks file inventory and hashes, not writing quality. The tests check packaging and installation, not model behavior. Keep generated files and local installations outside the source package when verifying it.

[Validation records](docs/VALIDATION.md) · [Platform details](docs/PORTABILITY.md) · [Behavioral acceptance cases](skills/ste-precision/tests/test-cases.md)

## Contributing and maintenance

Maintain the rules in `skills/ste-precision/`; keep the two README versions aligned. After intentional edits, follow the [maintenance guide](docs/MAINTENANCE.md) to review changes, regenerate the file manifest, and check a clean release snapshot. Changes to rewriting behavior also need relevant acceptance cases and recorded outputs.

[Source history and attribution](docs/PROVENANCE.md) · [Original export report](docs/EXPORT-REPORT.md)

## License

[MIT](LICENSE). You may use, modify and redistribute the project's original instructions, code and documentation, including commercially, while retaining the copyright and permission notice. The license provides no warranty. Referenced third-party standards and source material retain their own rights; see [license and attribution](LICENSE_STATUS.md).

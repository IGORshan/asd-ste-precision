# ASD-STE Precision

**Turn supplied material into clear, concise text for quick understanding and reference.**

ASD-STE Precision is an instruction-based skill by **Lishan Sun**, inspired by selected ASD-STE100 writing principles. It preserves necessary meaning, conditions and uncertainty while improving clarity. It is not a formal ASD-STE100 compliance checker or a replacement for fact-checking.

Source version: **0.5.1**. Portable export: **0.5.1-export.1**, prepared 2026-11-29.

## What it does

- **S / Short (default):** produce a concise, usable reference while retaining the information needed for the task.
- **L / Long:** permit useful additional explanation; it does not impose a minimum length.
- Rewrite, shorten, translate, or answer a question about supplied material when explicitly invoked.
- Keep source language for rewriting unless another language is requested. Preserve conditions, limits, exceptions and uncertainty.
- Ask briefly for content when neither usable material nor an actionable question is provided.

An ordinary request to “explain” does not automatically select Long. No fixed compression percentage is required. A faithful result may be as long as the source when necessary.

## Readiness and verification

**Source-package status: ready for repository review/upload by its owner.** The complete instruction tree, installation preparation, file references and release hashes have been checked. Target-application discovery and model execution in Codex CLI and Claude Code have **not** been tested in this export environment. There is no claim of universal model compatibility.

The original package supplies no reuse license. This export adds no license grant; see [License status](LICENSE_STATUS.md). Historical test reports are retained as historical evidence, not new cross-platform results. See [Portability](docs/PORTABILITY.md), [Validation](docs/VALIDATION.md) and [Export report](docs/EXPORT-REPORT.md).

## Quick start: Codex

Prerequisites: a Codex host that supports local skills and an existing project directory. The optional installer uses Python 3.9+ and no third-party packages. Run from this repository's root, replacing the project path:

```sh
python3 scripts/prepare_install.py --platform codex --project "/absolute/path/to/your-project"
```

This copies the **entire** canonical skill to `.agents/skills/ste-precision/` in that project. The installer refuses to overwrite an existing copy. Open the project in Codex and explicitly invoke:

```text
$ste-precision S
Rewrite this notice:
Only administrators can export records. Each export contains at most 500 records.
Attachments are excluded. The download link expires 24 hours after generation.
After expiry, an administrator must generate a new export.
```

Expected behavior: concise English that preserves administrator-only access, the 500-record maximum, attachment exclusion, the expiry time anchor and the need for a new export. No exact response string is required.

The bundled OpenAI metadata sets `allow_implicit_invocation: false`. Confirm that `ste-precision` is discoverable in your host. Do not assume another existing skill with the same name is this export.

## Quick start: Claude Code

From this repository's root:

```sh
python3 scripts/prepare_install.py --platform claude --project "/absolute/path/to/your-project"
```

This copies the same complete skill into `.claude/skills/ste-precision/` and adds Claude's `disable-model-invocation: true` frontmatter setting to the installed copy. The instruction body stays identical to the canonical source. No separate Claude source fork is maintained.

Open that project in Claude Code and use `/ste-precision`, followed by the material and an optional S/Short or L/Long instruction. For example:

```text
/ste-precision L
Explain this notice using only the supplied material:
Drafts remain editable after submission, but edits do not change the submitted copy.
A reviewer must return the submission before its author can replace that copy.
```

The installer prepares local files only; it does not install Claude Code, log in, grant permissions, start a model, or verify runtime discovery. Follow the target application's current local-skill behavior if it differs. Official documentation links and review date are in [Portability](docs/PORTABILITY.md).

## Other agent hosts or plain chat

The canonical entry is [skills/ste-precision/SKILL.md](skills/ste-precision/SKILL.md). A file-capable agent can be explicitly instructed to read that entry and its applicable relative references, then apply ASD-STE Precision to supplied material. Copy the entire directory, not SKILL.md alone.

In a plain chat, provide the entry and the referenced rule files through the host's supported attachment/context mechanism. File access and context limits vary. This is manual application of instructions, not automatic skill discovery. Preserve explicit invocation and the source's normal permission boundaries. No provider-specific API or credential is required by the rewriting rules themselves; model access belongs to the chosen host.

## Repository contents

| Path | Purpose |
| --- | --- |
| `skills/ste-precision/` | One canonical, self-contained skill, including rules, icon, acceptance cases and historical evidence |
| `examples/requests.md` | Ready-to-copy S, L and source-only requests |
| `scripts/prepare_install.py` | Prepare a complete Codex or Claude project-local installation |
| `scripts/verify_package.py` | Verify the exported release inventory and bytes |
| `tests/test_export.py` | Installation/packaging tests; does not invoke an LLM |
| `docs/PORTABILITY.md` | Capability mapping and target verification limits |
| `docs/PROVENANCE.md` | Author, source version, adaptation and attribution |
| `docs/EXPORT-REPORT.md` | Resource decisions, privacy changes and release status |
| `docs/VALIDATION.md` | Checks executed for this export and checks not run |
| `docs/source-file-map.json` | Source-to-export file mapping and hashes |
| `export-manifest.json` | Final release inventory and SHA-256 hashes |

## Verify and maintain

```sh
python3 -B scripts/verify_package.py
python3 -B -m unittest discover -s tests -v
```

The hash check verifies the supplied snapshot, not whether its instructions are safe or its outputs correct. After intentional edits, the release hashes must be regenerated; a mismatch is expected until then. Keep the canonical skill as the only maintained rule source. For an existing local installation, compare and preserve local customizations before replacing it; the installer never overwrites it automatically.

Behavioral acceptance criteria are in [test-cases.md](skills/ste-precision/tests/test-cases.md). Run representative requests in each target model/host before claiming support, and keep new results separate from inherited reports. To upload to a repository, use the **contents** of this extracted directory so this README sits at the repository root.

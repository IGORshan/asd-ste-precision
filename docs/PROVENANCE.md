# Provenance and changes

- Author: **Lishan Sun**, as credited by the supplied package.
- Original product/display name: **ASD-STE Precision**.
- Original stable skill name: `ste-precision`.
- Source version: **0.5.1**, retrieved from the author's current private account package on 2026-11-29.
- Initial portable export: **0.5.1-export.1**. Current repository package: **0.5.1-export.2**.
- Public repository: [IGORshan/asd-ste-precision](https://github.com/IGORshan/asd-ste-precision). The initial upload was commit `c40ba3d6bf8750745a330bd5c4dedb6b7c5d7ae2`.
- The original source-to-export mapping is recorded in [source-file-map.json](source-file-map.json). It describes export.1, not later repository documentation changes. Current release hashes are in [export-manifest.json](../export-manifest.json). Private account/release identifiers are intentionally omitted.

## Preserved

All 14 files in the original inner source tree are represented in the canonical exported skill. The four rule/reference documents, source icon, acceptance test document and unaffected historical test reports retain their original bytes. Original test conclusions, including limitations and failed/revise findings, are not upgraded to current passes.

## Initial export changes

- The canonical SKILL.md changes one invocation-recognition sentence to allow Claude's slash command and explicit file-based application. Its remaining text is preserved.
- OpenAI UI YAML is normalized, icon paths are explicitly relative, and legacy product restrictions are removed; explicit-only invocation remains.
- Three historical reports replace private paths/identifiers with labelled anonymous descriptions. Each has an export note. Prompts and outputs retain their substantive content.
- New repository documentation, examples, a local installation helper, a release-byte verifier and packaging tests are added outside the canonical skill.
- The outer account-plugin manifests, duplicate forwarding SKILL.md and wrapper UI metadata are not included. They were transport/listing wrappers, not additional behavior. The author name is retained here; the account email is omitted.

## Repository package 0.5.1-export.2

- Added the missing `.gitignore` and regenerated the complete release inventory.
- Rewrote the English README and added a linked Simplified Chinese README. Initially, English presented the historical F04 example; Chinese presented the historical RoomFlow example. On 2026-11-30, the English main example was replaced with the owner-selected KV cache explanation and S rewrite generated in the development conversation. The Chinese main example was subsequently replaced with the 听记 pilot source and skill output, with a disclosed clarification of the summary-update condition. The owner then selected an in-context continuous-batching explanation and S rewrite as the Chinese main example; the two pilot records remain unchanged. Their evidence provenance is recorded in [Validation](VALIDATION.md).
- Added maintainer manifest regeneration, release regression tests, and backup-first installation update instructions.
- Added the owner-selected MIT license, including a copy in the installable skill directory. The existing rewriting rules and historical outputs remain unchanged.

## Attribution

The skill identifies itself as inspired by selected ASD-STE100 principles. References to ASD-STE100 and FAA guidance remain in the original rule files. The package does not contain the full ASD-STE100 standard or controlled dictionary, and does not claim certification or official affiliation.

Calibration/example records retain their named source context, including the Accenture brochure example and Mozilla Reader View historical trial. They are examples and reports, not current product documentation. Historical external attachments used for some trials are not bundled or required for normal rewriting; those particular trials cannot be fully reproduced from this package alone.

## License

The initial private source and export.1 had no reuse license. On 2026-11-29 the owner selected the [MIT License](../LICENSE) for the project’s original contributions. This does not relicense referenced third-party material. See [License and attribution](../LICENSE_STATUS.md).

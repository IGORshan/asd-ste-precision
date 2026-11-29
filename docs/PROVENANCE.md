# Provenance and changes

- Author: **Lishan Sun**, as credited by the supplied package.
- Original product/display name: **ASD-STE Precision**.
- Original stable skill name: `ste-precision`.
- Source version: **0.5.1**, retrieved from the author's current private account package on 2026-11-29.
- Portable export revision: **0.5.1-export.1**.
- No public upstream repository was supplied. No repository URL or public source commit has been invented.
- Exact original file digests and exported counterparts are recorded in [source-file-map.json](source-file-map.json). Private account/release identifiers are intentionally omitted.

## Preserved

All 14 files in the original inner source tree are represented in the canonical exported skill. The four rule/reference documents, source icon, acceptance test document and unaffected historical test reports retain their original bytes. Original test conclusions, including limitations and failed/revise findings, are not upgraded to current passes.

## Changed

- The canonical SKILL.md changes one invocation-recognition sentence to allow Claude's slash command and explicit file-based application. Its remaining text is preserved.
- OpenAI UI YAML is normalized, icon paths are explicitly relative, and legacy product restrictions are removed; explicit-only invocation remains.
- Three historical reports replace private paths/identifiers with labelled anonymous descriptions. Each has an export note. Prompts and outputs retain their substantive content.
- New repository documentation, examples, a local installation helper, a release-byte verifier and packaging tests are added outside the canonical skill.
- The outer account-plugin manifests, duplicate forwarding SKILL.md and wrapper UI metadata are not included. They were transport/listing wrappers, not additional behavior. The author name is retained here; the account email is omitted.

## Attribution

The skill identifies itself as inspired by selected ASD-STE100 principles. References to ASD-STE100 and FAA guidance remain in the original rule files. The package does not contain the full ASD-STE100 standard or controlled dictionary, and does not claim certification or official affiliation.

Calibration/example records retain their named source context, including the Accenture brochure example and Mozilla Reader View historical trial. They are examples and reports, not current product documentation. Historical external attachments used for some trials are not bundled or required for normal rewriting; those particular trials cannot be fully reproduced from this package alone.

## License

No source LICENSE/NOTICE file or license declaration was supplied. No new license has been selected. See [License status](../LICENSE_STATUS.md). Preserve this provenance and the original attribution when preparing a later release.

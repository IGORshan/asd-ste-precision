# Installation and maintenance

First-time users can start with the [README](../README.md#get-started) and ask an agent to handle installation. Reading this guide is not a prerequisite for using the skill. It provides the operational steps for an agent with file and command access, or for someone installing or maintaining the files manually.

## Install

An installation agent should:

1. Use the host and existing project directory specified by the user. Ask for either if it is missing. Check that Python 3.9+ and the necessary file and command access are available.
2. Obtain the repository separately from the installed copy. From its root, run `python3 -B scripts/verify_package.py`. This detects missing or changed package files before they are copied. If it fails, identify the problem or obtain a complete copy; do not regenerate the manifest to make a download pass.
3. Run the installer for the selected host. If an installation already exists, use the backup and update procedure below to preserve customizations.
4. Check discovery and an explicit invocation in the host when accessible. Report the installed path, completed checks, and anything the user still needs to do. File copying alone does not establish that the host can invoke the skill.

For Codex, run from the repository root:

```sh
python3 -B scripts/prepare_install.py --platform codex --project "/absolute/path/to/your-project"
```

For Claude Code, use `--platform claude`. The installer refuses to overwrite an existing skill.

| Host | Installed directory |
| --- | --- |
| Codex | `<project>/.agents/skills/ste-precision/` |
| Claude Code | `<project>/.claude/skills/ste-precision/` |

Open the project in the host and confirm discovery and one explicit invocation. See the [README](../README.md#get-started) for examples.

## Update an installed copy

1. Obtain the new repository version in a separate directory and run the [package checks](VALIDATION.md#package-and-installation-checks).
2. Compare its `skills/ste-precision/` directory with the installed copy. Preserve any custom edits you need. Claude's installed `SKILL.md` has an added `disable-model-invocation: true` setting; that difference is expected.
3. Move the installed directory to an unused backup location outside **all host skill-discovery directories**. For example, for Codex:

   ```sh
   mv "/absolute/path/to/your-project/.agents/skills/ste-precision" "/absolute/path/to/backups/ste-precision-before-update"
   ```

   Replace both paths. The backup's parent directory must exist and the destination must be unused. For Claude, the source is `.claude/skills/ste-precision`.
4. Run the installation command from the new repository. Restore selected customizations, then check discovery and a representative request in the host.
5. To roll back, move the new installation out of the discovery directory and move the backup back to its original path. Keep the backup until you accept the update.

## Uninstall

Move the installed `ste-precision` directory outside host discovery, as in the backup step above. Reload the host if its skill list is cached. You can delete the backup when you no longer need it; other skills require no changes.

## Maintainer checks

The following steps are for changes to the distributed repository. They are not needed each time someone uses the skill. Use a Git checkout: an extracted archive can be verified, but manifest regeneration requires Git.

`export-manifest.json` lists release files and a SHA-256 checksum for each file. After an intentional edit, the recorded checksums need updating so the verifier can distinguish the new release from missing or altered files. Installation tests separately check the helper scripts; neither process evaluates model answers.

| Operation | Purpose | When it is needed |
| --- | --- | --- |
| Verify package files | Detect an incomplete copy or bytes that differ from the release manifest. | Before installation or an update; the installing agent can run this. |
| Regenerate the manifest | Record the intended file inventory and checksums after repository changes. | When preparing a changed release, not during an ordinary installation. |
| Run regression tests | Check installation, manifest handling, and the development checkers against their fixtures. | Before publishing repository changes. |
| Verify a clean archive or clone | Check the files actually committed or published, including hidden files. | Before and after publishing a release. |

1. Keep writing rules in `skills/ste-precision/`, usage instructions aligned in both READMEs, and both `LICENSE` copies identical. For rule changes, run the affected [behavioral cases](../skills/ste-precision/tests/test-cases.md) and review actual outputs.
2. Review changes and stage only intended paths with `git add <paths>`, including additions and removals. The updater selects files from Git's index but hashes their current working-tree contents.
3. Run:

   ```sh
   python3 -B scripts/update_manifest.py
   python3 -B scripts/verify_package.py
   python3 -B -m unittest discover -s tests -v
   git diff --check
   git add export-manifest.json
   git diff --cached
   ```

4. Commit after reviewing the staged changes. If you edit files again, stage those edits, regenerate the manifest, and repeat the checks. Do not regenerate it merely to silence a failed check on a download.

After committing, verify a clean snapshot, including hidden files:

```sh
release_check_dir=$(mktemp -d)
git archive HEAD | tar -x -C "$release_check_dir"
python3 -B "$release_check_dir/scripts/verify_package.py"
python3 -B -m unittest discover -s "$release_check_dir/tests" -v
```

The temporary directory remains available for inspection. Publish the committed files and verify a fresh clone after upload.

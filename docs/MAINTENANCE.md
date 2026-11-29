# Installation updates and repository maintenance

## Update an installed copy

The installer intentionally refuses to overwrite an existing skill. To update:

1. Obtain the new repository version in a separate directory and run its verification commands before installing.
2. Compare its `skills/ste-precision/` with your installed directory. For Claude, the installer adds `disable-model-invocation: true` to `SKILL.md`; that difference is expected. Keep any custom edits you still need.
3. Move the existing installed directory to an unused backup location **outside all host skill-discovery directories**. For Codex the installed directory is `<project>/.agents/skills/ste-precision/`; for Claude it is `<project>/.claude/skills/ste-precision/`. Moving it removes the old active copy while preserving rollback.
4. From the new repository root, rerun the appropriate `prepare_install.py` command from the README. Restore selected customizations deliberately, then test discovery and one representative request in the host.
5. If the update fails, move the new copy out of the discovery directory and restore your backup to its original location. Keep the backup until you accept the new behavior.

To uninstall, move the installed `ste-precision` directory outside host discovery. Other skills in the project need no changes. Reload the host if its skill list is cached.

## Change the repository

Keep rewriting rules in the canonical `skills/ste-precision/` tree. Update both README languages when usage changes. Keep the root and bundled `LICENSE` copies identical. Do not rewrite historical outputs to look like results of a newer version.

For a rule change, run affected [behavioral cases](../skills/ste-precision/tests/test-cases.md), record actual inputs and outputs, and separate model review from human acceptance. Packaging tests do not run those cases.

## Regenerate the release manifest

Use a Git checkout with Python 3.9+ and Git. An extracted archive can be verified without Git, but manifest regeneration uses Git's index to select release files. The updater hashes **current working-tree bytes** for those selected files; it preserves the manifest's other metadata.

1. Review `git status --short` and `git diff`. Update package version/date metadata and README versions when preparing a new package. Preserve historical report versions.
2. Stage each intended addition, modification and removal with `git add <paths>` or `git add -u`. New files must be staged before regeneration; unrelated untracked files are never included automatically. Review the staged paths.
3. Run:

   ```sh
   python3 -B scripts/update_manifest.py
   python3 -B scripts/verify_package.py
   python3 -B -m unittest discover -s tests -v
   git diff --check
   git diff -- export-manifest.json
   git add export-manifest.json
   ```

4. Review the final staged diff before committing. If you edit files again, repeat regeneration and validation. Confirm the committed snapshot with the procedure below.

Regeneration is for intentional, reviewed changes. Do not use it to hide a missing or damaged download. It refuses a missing tracked file and does not silently remove it from the manifest. To intentionally remove a release file, stage its deletion first.

The verifier checks the **exact release inventory**, excluding only the root manifest itself and Git history. `.gitignore` prevents accidental Git additions; it does not exempt files from the verifier. Local caches, notes, or an installation inside the source tree can therefore cause a failure. Keep them outside the release tree, or check a clean committed snapshot. Use `-B` to avoid Python bytecode caches.

## Verify the committed snapshot

From the repository root, after committing:

```sh
release_check_dir=$(mktemp -d)
git archive HEAD | tar -x -C "$release_check_dir"
python3 -B "$release_check_dir/scripts/verify_package.py"
python3 -B -m unittest discover -s "$release_check_dir/tests" -v
```

This checks only committed files and includes dotfiles such as `.gitignore`. The temporary directory remains available for inspection and can be removed afterward. Neither command invokes an AI model or proves host compatibility.

Publish from Git or a verified Git archive so hidden files are retained. Verify a fresh clone after upload; checking only the pre-upload folder cannot detect an omitted upload.

# Example requests

Use `$ste-precision` in Codex, `/ste-precision` in Claude Code, or explicitly ask a file-capable host to apply the bundled ASD-STE Precision instructions. These are examples, not recorded execution results. Default to S when no mode is supplied.

## Short rewrite

```text
$ste-precision
Only administrators can export records. Each export contains at most 500 records.
Attachments are excluded. The download link expires 24 hours after generation.
After expiry, an administrator must generate a new export.
```

Check access restriction, upper bound, attachment exclusion, expiry time anchor and re-export requirement. Preserve English unless translation is requested.

## Chinese source with state distinctions

```text
$ste-precision S
只有审核员可提交报告。系统先保存本地副本，再上传。“已保存”不代表服务器已收到。
上传失败时保留本地副本，并通知审核员；审核员可手动重试。
只有显示“提交完成”后，其他成员才能查阅。
```

Check the actor, action order, local-versus-server state, both failure outcomes, optional retry and member visibility condition.

## Modest explanation

```text
$ste-precision L
Explain this notice using only the supplied material:
Drafts remain editable after submission, but edits do not change the submitted copy.
A reviewer must return the submission before its author can replace that copy.
```

Do not invent approval mechanics, deadlines or automatic synchronization. L permits explanation without requiring padding.

## Missing source

```text
$ste-precision S
Rewrite the document I have not provided yet.
```

Ask for the document; do not invent one or claim a completed rewrite.

## Source-only question

```text
$ste-precision
Using only this note, which database version does our production system use?
Note: The platform team maintains production. The release window is Tuesday evening.
```

State that the version is not supplied. Do not infer an organization-specific fact.

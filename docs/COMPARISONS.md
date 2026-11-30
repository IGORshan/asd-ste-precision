# Rewrite comparisons

These excerpts show two choices a rewrite can make: how to group information and which optional details to omit.

## Comparison setup

Each full source was rewritten once with a plain prompt and once with the same task plus the S-mode rules from skill version 0.5.1 ([rule snapshot](https://github.com/IGORshan/asd-ste-precision/tree/ea69b85/skills/ste-precision)). The four outputs came from separate contexts with the same inherited model configuration. Exact backend and sampling parameters were not separately controlled.

The English prompt was:

> Rewrite the following material so it is concise, natural, and easy to consult. Preserve the core information, necessary conditions, exceptions, and limits. Do not add facts absent from the source. You may remove repetition and irrelevant background, and choose a suitable format. Output only the rewrite.

The Chinese case used the equivalent instruction in Chinese. The excerpts below retain the original wording and formatting; they are selections from the full outputs, not additional runs.

## Chinese: separating two conditions

The full case described how a service answers questions using an internal knowledge base. This passage covers insufficient evidence and conflicting documents.

**Source excerpt**

> 如果片段不足以回答问题，服务应直接说明根据现有材料无法确定，而不能把模型自行补充的推测当成公司规定；如果两份有效文件的规定冲突，服务应列出冲突并引用双方，不自行选择其中一份作为最终结论。

**Plain prompt excerpt**

> - **材料不足或冲突**：材料不足时，应说明“根据现有材料无法确定”，不能将推测当作公司规定。两份有效文件冲突时，应列出冲突并引用双方，不自行裁定。

**Skill excerpt**

> - **材料不足：** 服务应说明“根据现有材料无法确定”，不能把模型补充的推测当成公司规定。
> - **文件冲突：** 两份有效文件的规定冲突时，服务应列出冲突并引用双方，不自行选定最终结论。

Both excerpts preserve the two conditions and their required responses. The plain prompt groups them together; the skill gives each condition a separate label for lookup.

## English: omitting an optional feature

The full case described a gradual rollout of a new model. This passage covers optional measurement export and the contents of monitoring records.

**Source excerpt**

> Operators can also download a CSV of the measurements if they want to inspect them elsewhere. The monitoring record contains timestamps, model versions, error codes and response times; it excludes prompt and answer text.

**Plain prompt excerpt**

> Operators can download measurements as a CSV. Monitoring records include timestamps, model versions, error codes, and response times. They exclude prompt and answer text.

**Skill excerpt**

> The monitoring record includes timestamps, model versions, error codes and response times. It excludes prompt and answer text.

The skill omits optional CSV export while retaining what monitoring records include and exclude. The plain prompt keeps the export option. Whether that option belongs in a short reference depends on the reader's task.

## What these samples establish

One reader preferred the skill output in both anonymous comparisons of the complete texts. This records a readability preference on two examples. It does not establish greater accuracy, faster reading, or consistent superiority across repeated runs, languages, or models.

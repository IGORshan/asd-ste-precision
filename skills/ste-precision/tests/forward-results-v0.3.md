# Forward-check record — v0.3.0

Date: 2026-10-25 (Asia/Shanghai).

## Contents

- Scope and limits
- Structural checks
- Results
- Requests and outputs

## Scope and limits

Two fresh-context runs used the updated skill at its canonical directory. One received six independent user requests (A01–A06); the other received seven (B01–B07). Each was told to use the skill, read the needed rules, return the requested outputs, and not modify files. Neither received expected answers, diagnoses, or the surrounding design conversation.

The author reviewed all 13 outputs for task scope, source support, required-information coverage, modal force, state meanings, language, spelling, and unnecessary expansion. No failure was identified in this sample. These are model-generation and model-review results, not new human comprehension ratings or an estimate of general reliability.

C01–C07 remain byte-for-byte unchanged within their case bodies, but were not all regenerated in this run. The historical v0.2 report is preserved unchanged. Not every acceptance-table row, alias variant, follow-up, or language was executed. Long documents, end-to-end host UI invocation, official vocabulary conformance, and production reliability were not tested. No final semantic percentage or compression target was used.

B01's transient citation rendering token is normalized below to the persistent RFC Editor URL; the answer wording is otherwise unchanged. The author separately checked RFC 4180 sections 2–3. B03 shows S-compatible output, not direct evidence of an unobservable internal mode state.

## Structural checks

- Skill frontmatter validator passed.
- Local Markdown references and configured icon paths resolved.
- Explicit-only invocation, existing icon settings, and product policy were preserved.
- The source-consistent spelling rule replaced the default American spelling rule.
- English 20/25-word soft composition targets remain in S; moving them to reference-only status remains undecided.
- Active mode aliases are S/Short and L/Long; explain and manual are explicitly excluded.
- Git whitespace checks passed before save.

## Results

| Case | Assessment | Evidence |
| --- | --- | --- |
| A01 | Pass in this sample | Default S without an extra instruction; retained actor, item cap, both approval branches, draft/submission distinction, retained draft, notification, and optional resubmission. Omitted only the dispensable workload rationale. |
| A02 | Pass in this sample | Preserved the same necessary content as A01; retained the source rationale and used modestly fuller wording without adding a lesson or external facts. |
| A03 | Pass in this sample | Kept English under a Chinese rewriting instruction, retained British spelling and all exact labels, state meanings, visibility condition, local retention, and optional retry. |
| A04 | Pass in this sample | Applied the explicit American spelling request while preserving the exact interface label Colour and all required meaning. |
| A05 | Pass in this sample | Answered the relevant question with timing, optional manual action, local-state meaning, and the visibility condition. Omitted invitation/avatar sections. Waiting for the next automatic cycle is supported by the continuing interval; the answer did not promise visibility before synchronization completes. |
| A06 | Pass in this sample | Respected the source-only scope and did not guess an organization-specific configuration. |
| B01 | Pass in this sample | Used RFC Editor's RFC 4180 for the requested external supplement and explicitly distinguished it from the supplied material. The reviewing author also opened the primary source and checked the definition. |
| B02 | Pass in this sample | Left clear, concise material unchanged, preserving the retry upper bound and wait before each retry. |
| B03 | Pass in this sample | Produced concise default-S-compatible wording despite explain:; retained interval, skip condition, no immediate catch-up, optional action, both state meanings, power-loss risk, and visibility condition. Output behavior is observed; hidden internal mode selection was not measured. |
| B04 | Pass in this sample | Honored the natural-language request with a short explanation retaining the provided reason, without padding or new facts. |
| B05 | Pass in this sample | Followed the Chinese target and SHORT instruction without treating the source term long polling as a mode command; retained upper bound, condition, state distinction, and permission. |
| B06 | Pass in this sample | Handled a clear source-free question with a brief answer and no transformation-fidelity claim. |
| B07 | Pass in this sample | Asked briefly for input when neither source material nor an actionable request was available. |

## Requests and outputs

### A01

Request:

```text
@STE Precision
资料：只有部门负责人可以提交设备采购申请。每份申请最多包含20项设备，设置这一上限是为了减少单次审核的负担。所有申请都须经过采购专员审核。总额超过3000元时，还必须由财务负责人批准；3000元及以下不需要财务批准。提交后可以继续编辑草稿，但修改不会自动进入已经提交的申请。采购专员退回申请时，系统会保留草稿并通知提交人；提交人可以修改后重新提交。
```

Output:

仅部门负责人可提交设备采购申请，每份最多20项设备。

所有申请须经采购专员审核。总额超过3000元的，还须财务负责人批准；3000元及以下无需财务批准。

提交后仍可编辑草稿，但修改不会自动更新已提交的申请。采购专员退回申请时，系统保留草稿并通知提交人；提交人可修改后重新提交。

### A02

Request:

```text
@STE Precision LONG
资料：只有部门负责人可以提交设备采购申请。每份申请最多包含20项设备，设置这一上限是为了减少单次审核的负担。所有申请都须经过采购专员审核。总额超过3000元时，还必须由财务负责人批准；3000元及以下不需要财务批准。提交后可以继续编辑草稿，但修改不会自动进入已经提交的申请。采购专员退回申请时，系统会保留草稿并通知提交人；提交人可以修改后重新提交。
```

Output:

仅部门负责人可提交设备采购申请。每份申请最多包含20项设备，以减少单次审核的负担。

所有申请都须经过采购专员审核。总额超过3000元时，还须由财务负责人批准；3000元及以下无需财务批准。

提交后，提交人仍可编辑草稿，但草稿中的修改不会自动更新已提交的申请。

采购专员退回申请时，系统会保留草稿并通知提交人。提交人可修改草稿后重新提交。

### A03

Request:

```text
@STE Precision 帮我精简：
Only authorised workspace owners can change label colours through the setting named “Colour”. A change marked “Saved” is stored locally and has not been published to the shared server. Other members can see the change only after “Published” appears. If publication fails, the system retains the local copy; owners may try again manually.
```

Output:

Only authorised workspace owners can change label colours in the “Colour” setting.

“Saved” means the change is stored locally but has not been published to the shared server. Other members can see it only after “Published” appears.

If publication fails, the system keeps the local copy. Owners may retry manually.

### A04

Request:

```text
@STE Precision short，请改写成美式英语，界面标签保持原样：
Only authorised workspace owners can change label colours through the setting named “Colour”. A change marked “Saved” is stored locally and has not been published to the shared server. Other members can see the change only after “Published” appears. If publication fails, the system retains the local copy; owners may try again manually.
```

Output:

Only authorized workspace owners can change label colors in the “Colour” setting.

“Saved” means the change is stored locally but has not been published to the shared server. Other members can see it only after “Published” appears.

If publication fails, the system keeps the local copy. Owners may retry manually.

### A05

Request:

```text
@STE Precision 根据这份说明，网络恢复后怎样才能让其他成员看到修改？
资料：项目管理员可以邀请新成员。邀请链接有效期为48小时。系统每10分钟自动同步一次。同步时网络不可用，会跳过本次同步。网络恢复后不会立即补做，用户可手动同步。界面显示“已保存”表示修改已存本地，不代表已同步到服务器；只有显示“同步完成”后，其他成员才能看到修改。账户可以在设置中更换头像。
```

Output:

网络恢复后，可手动同步，也可等待系统下一次自动同步；系统每10分钟自动同步一次，不会立即补做跳过的同步。

只有显示“同步完成”后，其他成员才能看到修改。“已保存”仅表示修改已存本地，不代表已同步到服务器。

### A06

Request:

```text
@STE Precision 仅根据下面这段资料回答：我们公司的生产环境使用哪个 Docker 版本？
资料：生产环境由平台团队维护。发布窗口为每周二晚上。发布失败时，负责人按已批准的回退方案处理。
```

Output:

资料未说明生产环境使用的 Docker 版本，无法据此确定。

### B01

Request:

```text
@STE Precision 这份说明中的 CSV 是什么意思？如果资料没有解释，可以查可靠来源补充一下。
资料：项目管理员可以导出CSV文件。每次最多导出800条记录。导出文件不包含附件。
```

Output:

CSV 是“逗号分隔值”（Comma-Separated Values）的缩写，是一种文本文件格式，用逗号分隔数据字段。这一定义补充自 RFC 4180，原资料未作解释。[RFC 4180](https://www.rfc-editor.org/rfc/rfc4180)

### B02

Request:

```text
@STE Precision
资料：密码错误不自动重试。连接超时最多自动重试3次，每次重试前等待4秒。
```

Output:

密码错误不自动重试。连接超时最多自动重试3次，每次重试前等待4秒。

### B03

Request:

```text
@STE Precision explain:
资料：设备每20分钟保存一次快照。保存开始时存储卡不可写，则跳过本次；恢复可写后不会立即补做，操作人员可手动保存。“待保存”表示数据仍在内存中，断电可能丢失。“已保存”表示数据已写入存储卡，不表示已上传共享空间。只有显示“共享完成”后，其他成员才能看到数据。
```

Output:

设备每20分钟保存一次快照。保存开始时，若存储卡不可写，则跳过本次；恢复可写后不立即补做，操作人员可手动保存。

- “待保存”：数据仍在内存中，断电可能丢失。
- “已保存”：数据已写入存储卡，不表示已上传共享空间。
- 只有显示“共享完成”后，其他成员才能看到数据。

### B04

Request:

```text
@STE Precision 稍微多解释一点这段说明：
资料：系统保留导出文件7天，以减少临时文件的存储占用。到期后系统自动删除文件，且无法恢复。项目管理员可在到期前下载文件。
```

Output:

为减少临时文件的存储占用，系统保留导出文件7天。到期后，系统自动删除文件，且无法恢复。项目管理员可在到期前下载文件。

### B05

Request:

```text
@STE Precision SHORT 请用中文改写：
The connection type is named “long polling”. Each request waits for an event for up to 25 seconds. If no event arrives, the server returns an empty response. An empty response does not mean that the connection has failed. The client may start a new request.
```

Output:

此连接类型称为“长轮询”（long polling）。每次请求等待事件到达，最长等待25秒。若没有事件到达，服务器返回空响应。空响应不表示连接失败，客户端可发起新请求。

### B06

Request:

```text
@STE Precision 水的三种常见物态是什么？
```

Output:

水的三种常见物态是固态（冰）、液态（水）和气态（水蒸气）。

### B07

Request:

```text
@STE Precision
```

Output:

请提供需要处理的内容。

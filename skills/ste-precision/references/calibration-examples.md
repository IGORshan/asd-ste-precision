# Calibration Examples — STE Precision v0.5

Use the user-approved examples C01–C07 and C09–C10 to interpret the rules, not as mandatory templates. C08 is an illustrative S/L pair based on an existing source; its exact L wording has not been separately rated by the user.

## Contents

- C01: Compact prose and useful structure
- C02: Dispensable background reason
- C03: Required state meaning and mechanism
- C04: Timing, permission, and visibility
- C05: Acceptable unchanged text
- C06: Independent conditional branches
- C07: A grouped reference manual
- C08: Modest L expansion
- C09: Glanceable product reference
- C10: Key steps from a detailed procedure

## C01 — Compact prose and useful structure

Source:

> 只有项目管理员可以导出数据。导出文件为 CSV 格式，内容仅限于当前筛选出的记录，不包括附件。发起导出后，系统会在后台继续处理，因此可以关闭页面，无需等待任务完成。导出完成后，系统会向发起人的邮箱发送下载链接。该链接自生成起24小时内有效；如果链接已失效，则需要重新导出。

Approved compact form:

> 仅项目管理员可导出。导出文件为 CSV，仅含当前筛选记录，不含附件。发起后可关闭页面，系统会继续在后台处理。完成后，系统向发起人邮箱发送下载链接。链接自生成起24小时内有效；失效后须重新导出。

Prefer this natural compact prose for a short unified reference. A small labeled list can also pass when it improves lookup. Reject telegraphic forms such as "处理：后台运行，发起后可关页" followed by densely packed abbreviated fields. Do not make this example a universal preference against bullets.

## C02 — Dispensable background reason

Source:

> 系统保留操作日志30天。日志满30天后自动删除，删除后无法恢复。设置这一保留期限是为了控制存储占用。管理员可以在日志删除前导出日志。

Approved S:

> 操作日志保留30天，到期自动删除且无法恢复。管理员可在删除前导出日志。

The storage rationale may be omitted for this reference task. Preserve the time limit, automatic deletion, irreversibility, actor, and opportunity to export. Restore the rationale if the user explicitly asks why this retention period exists.

## C03 — Required state meaning and mechanism

Source:

> 只有当状态灯熄灭后，才可以断开电源。状态灯亮起表示设备仍在写入数据；此时断电可能损坏数据。

Approved S:

> 状态灯熄灭后才可断电。亮灯表示设备仍在写入数据，此时断电可能损坏数据。

Rejected:

> 状态灯熄灭后才可断电；亮灯时断电可能损坏数据。

The rejected version retains the condition and risk but loses the operational meaning of the light. Keep "still writing data" as required information. Do not categorize it with the pure design rationale in C02.

## C04 — Timing, permission, and visibility

Source:

> 系统每隔10分钟自动同步一次，以减少频繁请求带来的服务器负担。如果同步时网络不可用，本次同步将被跳过，网络恢复后也不会立即补做，用户可以手动同步。界面显示“已保存”仅表示修改已经保存在本地，并不代表已经同步到服务器。只有出现“同步完成”提示后，其他成员才能看到这些修改。

Approved S:

> 系统每10分钟自动同步。同步时网络不可用，则跳过本次；网络恢复后不立即补做，可手动同步。
>
> “已保存”仅表示修改已存本地，不代表已同步到服务器；只有显示“同步完成”后，其他成员才能看到修改。

Do not change "可手动同步" to "后续需用户手动同步". Do not infer that automatic synchronization stops. Do not replace the other members' visibility condition with only "已到服务器". The server-load rationale is dispensable here; state meanings and visibility are not.

## C05 — Acceptable unchanged text

Source and acceptable S:

> 权限错误不自动重试。超时错误最多自动重试2次，每次重试前等待5秒。

Keep it unchanged if there is no justified improvement. Check concise natural style, clear logic, and appropriate structure as well as length. A zero compression ratio does not fail the task.

## C06 — Independent conditional branches

Source:

> 只有在部门负责人批准申请，并且财务完成核对后，系统才会安排付款。但是，金额不超过500元的申请不需要财务核对，仍然需要部门负责人批准。

Approved S:

系统仅在满足对应条件后安排付款：

- **500元及以下：** 部门负责人批准。
- **超过500元：** 部门负责人批准，且财务完成核对。

Repeating the approval requirement lets each branch stand alone. Preserve the inclusive threshold, conjunction, and scope of the exception.

## C07 — A grouped reference manual

Source:

> 仅项目管理员可以导入成员名单。系统支持CSV文件，每个文件最多包含500条记录，设置这一上限是为了控制单次处理的服务器负载。导入前，系统会检查每条记录的邮箱格式，以及邮箱是否已存在于工作区。邮箱格式错误或邮箱已存在的记录不会被导入，但不影响其他有效记录。界面显示“已接收”只表示文件已上传，尚未完成导入。任务完成后，系统会分别列出成功记录和失败记录。管理员应根据失败原因修正记录，并仅重新提交失败记录；已成功导入的记录无需再次提交。导入成功不会自动向新成员发送邀请，管理员需要另行发送邀请。

Approved S:

**导入要求**

- 仅项目管理员可导入成员名单。
- 文件须为 CSV 格式，每个文件最多500条记录。

**系统处理**

- 导入前，系统逐条检查邮箱格式，以及邮箱是否已存在于工作区。
- 格式错误或邮箱已存在的记录不导入；其他有效记录正常导入。

**状态与结果**

- **“已接收”：** 文件已上传，导入尚未完成。
- **任务完成后：** 系统分别列出成功和失败记录。

**管理员后续操作**

- 根据失败原因修正记录，仅重新提交失败记录。
- 另行向导入成功的新成员发送邀请；系统不会自动发送。

Omit the load rationale. The exclusive resubmission instruction already expresses that successful records need not be resubmitted. Keep system descriptions distinct from user actions. Do not number the two follow-up actions: the source does not require fixing all failed records before inviting successfully imported members.

## C08 — Modest L expansion (illustrative)

Use the same log-retention source as C02.

S, previously approved in C02:

> 操作日志保留30天，到期自动删除且无法恢复。管理员可在删除前导出日志。

Illustrative L:

> 为控制存储占用，操作日志保留30天。到期后，系统自动删除日志，且无法恢复。管理员可在删除前导出日志。

The L version retains the source's storage reason and uses slightly fuller wording. It adds no facts or mandatory sections. Do not make retaining every optional reason or producing more words a condition for passing L.

## C09 — Glanceable product reference

Source context (not the complete source): the user supplied an Accenture product brochure describing automated Employee Central data checks, business-driven or AI-assisted rules, scheduling, exception tracking, bulk correction, migration checks, audit and payroll uses, and hybrid master-data support. It also contained detailed feature lists, promotional claims, a customer story, company statistics, broader portfolio information, and contact details.

User-approved S:

**Accenture HR Audit and Compliance as-a-service**

| Item | Quick reference |
| --- | --- |
| **Purpose** | Automatically check HR data in SAP SuccessFactors Employee Central. |
| **Use cases** | Routine quality checks, migration checks, internal/external audits and payroll discrepancies. |
| **Main functions** | Schedule checks, track exceptions and apply bulk corrections. |
| **Rules** | More than 500 configurable business-driven or AI-assisted rules. |
| **Migration coverage** | Check consistency before, during and after migration. |
| **Hybrid support** | Check master data across SuccessFactors and on-premises SAP HCM or Employee Central Payroll. |

The user rejected two earlier rewrites as too long and approved this reference. The useful change was selecting core content and making it easy to locate, not preserving the brochure section by section in shorter sentences. Company statistics, contact details, promotional claims, the customer story, and secondary feature detail were not required for this overview. Preserve migration timing and the hybrid-system alternatives: these define capabilities and scope. Do not generalize the six-row layout into a mandatory template, or use this example to delete operational requirements in C01–C07.

## C10 — Key steps from a detailed procedure

Source context (not the complete source): a tennis-serving tutorial described stance and detailed foot positions, two grips and their effects, toss positioning and finger release, knee bend and upward drive, an optional wind-up, arm extension and racket contact, pronation, follow-through, and timing tips. The user rejected an initial S as too long and crowded, then clarified that omitting some technique detail can be appropriate when S presents only the key steps. The user approved the following revision and requested that the principle be saved.

User-approved S:

**Tennis serve**

1. **Position:** Stand behind the baseline. Aim diagonally into the opponent’s service court.
2. **Grip:** Use a Continental or Eastern Forehand grip.
3. **Toss:** Release the ball with your fingers, not your palm.
4. **Hit:** Bend your knees slightly, then drive upwards. Extend your arm and strike with the middle of the racket.
5. **Finish:** Follow through smoothly. For right-handers, finish with the racket head near the left hip.

Retain the main flow, but allow detailed foot placement, grip comparisons, optional wind-up, and pronation explanation to be omitted for this key-steps request. Keep the right-hander condition attached to the retained finish position. Do not turn the example into a fixed five-step template or treat it as independent verification of tennis technique. Bidirectional review must protect the selected workflow and its necessary conditions, not force every instructional detail back into S. Short references such as C03–C04 can already consist almost entirely of necessary information.

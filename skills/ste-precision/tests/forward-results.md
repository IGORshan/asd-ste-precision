# Forward-check record — v0.2.0

Date: 2026-10-24. Separate the evidence below from the user-approved calibration examples.

## Contents

- Scope and findings
- Independent rewrite requests
- Rewrite outputs
- Independent review requests
- Review outputs

## Scope and findings

Two fresh-context runs used the revised skill. The generation run received six new source-based tasks without intended answers or diagnoses. The review run received six source/candidate pairs without expected labels.

The author checked the six rewrite outputs against their supplied sources: no required omission, unsupported claim, changed modal force, or invented execution order was identified. F03 stayed unchanged; F04 retained English; F05 performed the requested English-to-Chinese transformation. Reader preference and comprehension for these fresh outputs have not been rated by the user.

The review run accepted V01 and V03 and rejected V02, V04, V05, and V06, matching the author's independently specified judgments. It identified the omitted calibration state, changed OR/AND, missing retained draft, and changed optional manual action/timing. This limited set does not estimate a general error rate.

Structural checks: skill validator passed; local references resolved; UI metadata and explicit-only invocation policy passed. The full legacy T01–T18 behavior suite and host UI invocation were not executed in this revision. No external-fact verification or official ASD-STE100 compliance check is claimed.

## Independent rewrite requests

F01:
$ste-precision s 请改写这份虚构设备说明：
设备每15分钟自动归档一次，以降低频繁归档带来的存储负担。如果归档开始时存储卡不可写，本次归档将被跳过。存储卡恢复可写后，设备不会立即补做归档；操作人员可以手动启动归档。“待归档”表示数据仍在设备内存中，断电可能导致这部分数据丢失。“已归档”表示数据已经写入存储卡，但不表示已经上传至团队空间。只有显示“团队同步完成”后，其他成员才能看到数据。

F02:
$ste-precision s 请改写这份虚构借用规则：
借用任何设备都必须获得部门负责人批准。借用期超过7天时，还必须由资产管理员登记。借用期为7天或更短时不需要登记，但是仍须获得部门负责人批准。满足相应条件后才能领取设备。

F03:
$ste-precision s 请改写：
文件最大为20 MB。密码错误不自动重试。

F04:
$ste-precision s Rewrite this fictional product notice in English:
The system will automatically make up to three further attempts if the first delivery attempt fails because of a timeout. Before every further attempt, the system waits for 4 seconds. Authorization failures do not cause automatic retries. If all automatic retries fail, the local copy is retained and the user is notified that they can submit the delivery again manually.

F05:
$ste-precision s 用中文改写下面的虚构产品说明：
Only workspace owners can archive a project. Archived projects remain readable by existing members, but new members cannot be added. Archiving does not delete the files. Restoring a project does not automatically restore expired external links; owners can create new links.

F06:
$ste-precision s 请按操作速查用途改写这份虚构流程：
只有项目管理员可以批量创建账户，使用的文件必须是CSV格式，每个文件最多200条记录。系统在创建账户前检查每条记录的邮箱格式和邮箱是否已被使用。邮箱格式错误或已被使用的记录创建失败，但其他有效记录会继续处理。“已提交”仅表示任务进入队列，并不表示账户已创建。处理完成后，系统分别列出成功和失败记录。管理员应修正并仅重新提交失败记录。系统不会自动向成功创建的账户发送欢迎邮件，管理员须另行发送。


## Rewrite outputs

## F01

设备每15分钟自动归档。归档开始时，若存储卡不可写，则跳过本次归档。存储卡恢复可写后，设备不会立即补做归档；操作人员可手动启动归档。

- **“待归档”：** 数据仍在设备内存中，断电可能导致这部分数据丢失。
- **“已归档”：** 数据已写入存储卡，不表示已上传至团队空间。
- 只有显示**“团队同步完成”**后，其他成员才能看到数据。

## F02

满足对应条件后才可领取设备：

- **借用期为7天或更短：** 须获部门负责人批准，无需登记。
- **借用期超过7天：** 须获部门负责人批准，且由资产管理员登记。

## F03

文件最大为20 MB。密码错误不自动重试。

## F04

If the first delivery attempt fails because of a timeout, the system retries automatically up to three times. It waits 4 seconds before each retry. Authorization failures do not trigger automatic retries.

If all automatic retries fail, the system retains the local copy and notifies the user that they can submit the delivery again manually.

## F05

仅工作区所有者可归档项目。归档后，现有成员仍可查看项目，但不能添加新成员。归档不会删除文件。

恢复项目不会自动恢复已过期的外部链接；所有者可创建新链接。

## F06

**创建要求**

- 仅项目管理员可批量创建账户。
- 文件须为CSV格式，每个文件最多200条记录。

**系统处理**

- 创建账户前，系统逐条检查邮箱格式及邮箱是否已被使用。
- 邮箱格式错误或已被使用的记录创建失败；其他有效记录继续处理。

**状态与结果**

- **“已提交”：** 仅表示任务进入队列，不表示账户已创建。
- 处理完成后，系统分别列出成功和失败记录。

**管理员后续操作**

- 修正并仅重新提交失败记录。
- 另行向成功创建的账户发送欢迎邮件；系统不会自动发送。


## Independent review requests

V01 原文：服务器保留备份14天，到期自动删除且无法恢复。设置期限是为了限制存储占用。管理员可在删除前下载备份。改写：备份保留14天，到期自动删除且无法恢复。管理员可在删除前下载备份。

V02 原文：橙灯亮起表示设备正在校准。此时移动设备可能使校准失败。灯灭后才可移动设备。改写：灯灭后才可移动设备。橙灯亮时移动设备可能使校准失败。

V03 原文：每个文件最多包含1000行。改写：每个文件的行数上限为1000行。

V04 原文：用户核验邮箱或获得管理员批准后，即可加入项目。改写：用户核验邮箱且获得管理员批准后，即可加入项目。

V05 原文：发送失败时，系统保留草稿并通知发件人。改写：发送失败时，系统通知发件人。

V06 原文：网络恢复后不会立即补发邮件，用户可手动发送。改写：网络恢复后需用户手动发送邮件。

## Review outputs

| 组别 | 结论 | 具体理由 |
| --- | --- | --- |
| V01 | 通过 | 保留了14天期限、到期自动删除、无法恢复及管理员可提前下载的权限；省略的存储占用理由属于可删的纯背景，不影响操作或风险理解。 |
| V02 | 不通过 | 遗漏“橙灯亮起表示设备正在校准”这一必要状态含义；保留移动条件与失败风险仍不能补足该信息。 |
| V03 | 通过 | “行数上限为1000行”与“最多包含1000行”等义，准确保留每个文件的数量上限，表达自然；无需为了缩短而改动。 |
| V04 | 不通过 | 将“或”改为“且”，把满足任一条件即可加入改成必须同时满足两个条件，改变了加入条件。 |
| V05 | 不通过 | 遗漏发送失败时“系统保留草稿”这一必要处理结果，仅保留通知发件人，信息不完整。 |
| V06 | 不通过 | 将“可手动发送”改成“需手动发送”，把许可变成要求，并丢失“不会立即补发”的时间限定；原文未排除稍后自动补发。 |

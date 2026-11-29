# STE Precision v0.5 — Fresh-input check, 2026-11-25

> Export note (2026-11-29): private paths and storage identifiers are anonymized. Original test inputs, outputs, conclusions and dates are retained. This is historical evidence, not a new execution.

## Contents

- Setup and limits
- Results
- Frozen review criteria
- Inputs and raw outputs
- Follow-up

## Setup and limits

Three new Chinese simulated documents were authored for this evaluation: a meeting-room product introduction, a paper-to-PDF tutorial, and cancellation/rescheduling rules. They are fictional test inputs, not descriptions of verified real products or services. The four generation runs used four fresh-context agents: one for each input and a second independent run of C. Each inherited the parent model configuration; no model override was supplied. Exact sampling parameters were not separately controlled.

Every run received only a skill invocation, the installed skill path, its source, and output-delivery instructions. No explicit S command, desired length, desired layout, expected answer, or diagnosis was supplied. Default S was therefore exercised. The task was to read SKILL.md and applicable rules, save the final body, and return the same body. Skill files were not to be edited.

The parent froze the review criteria in orchestration state before generation and wrote this report after all four runs completed. Existing calibration examples remained available within the skill. The same parent authored the source and reviewed the outputs, so this is not independent human evaluation. All three sources are Chinese and simulated; cross-language output, L, external verification, and ordinary real-document use were not newly tested.

Rule-file SHA-256 hashes were captured before generation and checked after completion: all six captured runtime instruction/metadata files were unchanged. No corrective prompt, hidden rewrite, or changed rule was applied to these four outputs. Original Markdown bodies below are unedited.

### Timing method

Elapsed time runs from the orchestration launch marker immediately before dispatch to the saved output file's modification timestamp. It includes dispatch, skill reading, generation and saving. It excludes final-response rendering and later parent review, and is not ChatGPT client end-to-end latency. Minor dispatch/clock differences can affect it. Runs overlapped. Do not present these figures as a speed guarantee or as pure model decoding time.

Character counts include Chinese characters, Latin letters, numbers and punctuation. Whitespace and Markdown table separators/formatting markers are excluded; headings and field labels remain counted. Compression is source-to-output within Chinese, not an acceptance threshold.

## Results

| Run | Source characters | Output characters | Reduction | Task elapsed | Source fidelity review | Usability |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| A | 516 | 229 | 56% | 49.4 s | No required omission or unsupported change found in this sample | Length accepted by user, 2026-11-25 |
| B | 588 | 286 | 51% | 49.1 s | No required omission or unsupported change found in this sample | Length accepted by user, 2026-11-25 |
| C | 435 | 244 | 44% | 60.5 s | No required omission or unsupported change found in this sample | Length accepted by user, 2026-11-25 |
| C repeat | 435 | 299 | 31% | 58.1 s | No required omission or unsupported change found in this sample | Revise: optional reminder branch returned |

The product output retains purpose, primary functions, capacity and integration limits. Its automatic-release condition remains intact. The tutorial preserves page completeness, PDF format selection, merging, and verification before sending. Both C outputs preserve the time anchors and inclusive thresholds, one-change maximum, conjunctive approval conditions, pending-request state, credit-versus-cash distinction, and venue-cancellation exception.

The C repeat is 55 characters longer (22.5%). Its layout changes from grouped paragraphs to a table plus lists. Wording/layout variation alone does not fail. The substantive usability issue is that the repeat reintroduces the optional reminder settings, which do not affect the cancellation/rescheduling workflow. The first C run omits them.

Before human review, the parent judged B's detailed capture/export items and C's first-run rescheduling paragraph somewhat dense. The user subsequently said, “目前这三份的篇幅我都觉得可以接受。” This accepts the lengths of A, B and the first C output; the earlier density concern is not an outstanding length failure for these three. Source fidelity remains model-reviewed, not independently human-verified. C repeat has not received explicit human acceptance, and its optional reminder branch remains a selection concern.

## Frozen review criteria

### A — 产品介绍

- 企业内部会议室预约；人数/设备筛选空闲房间
- 最多100间/工作区
- 外部日历仅单向读取忙闲，不回写预约
- 不支持对外售票/收费预订
- 若保留自动释放，必须保留管理员启用及开始后10分钟无人签到条件；不能泛化为总是自动释放

### B — 操作教程

- 拍摄/裁剪保证整页文字完整清楚
- 逐页收集并排序
- 改选PDF（默认JPG不能被误当PDF）
- 多页选择合并为一个文件，否则逐页输出
- 保存后核对页数/顺序/完整再分享；不强制分享
- 可整支省略滤镜/OCR/密码/压缩/相册路线；若保留滤镜注意文字消失条件

### C — 带条件的流程

- 原预约课程开始前的计时基准
- ≥24小时取消退课时余额而非现金
- <24小时取消或缺席扣课时
- 每预约最多改期一次
- ≥6小时提交改期申请
- 目标有名额且工作人员确认
- 申请≠成功，确认前原预约仍有效
- 场馆取消退课时，不受24小时限制且不占改期次数

## Inputs and raw outputs

Common request framing (the skill instruction and source were passed together):

> 使用 @ste-precision，技能位于 [installed skill directory]。请读取 SKILL.md 及适用规则处理以下材料。把最终正文原样保存到 [output path]，并在最终回复中给出同样正文。不要修改技能文件。

Output paths were under [temporary evaluation directory]: product.md, tutorial.md, conditions.md and conditions-repeat.md. For the repeat, only the output path differed; the source and remaining request text were identical.

### A — Input

RoomFlow：让团队更方便地找到会议室
RoomFlow 是面向企业内部的会议室预约工具。员工可以在浏览器中按人数和所需设备筛选空闲会议室，查看平面图后完成预约。预约变更会通过电子邮件通知参与人，减少来回确认。它不支持对外售票或收费预订。
系统还可以自动释放未使用的预约：只有企业管理员启用签到规则后，开始后10分钟仍无人签到的预约才会被释放。管理员可以关闭这条规则，关闭后不会自动释放。
RoomFlow 可读取 Microsoft 365 或 Google Calendar 的忙闲信息，帮助员工避开已有安排。这项连接是单向读取，不会把在 RoomFlow 中创建的预约写回外部日历。每个工作区最多管理100间会议室。
为了满足不同办公室的偏好，系统提供浅色与深色界面，会议室可以使用自定义照片和颜色标签。管理员可以下载每月的会议室使用报告，并调整通知邮件的标志和页脚。导入会议室时可以逐一填写，也可以使用CSV表格批量添加。
一位试用客户表示：“过去找会议室很费劲，现在感觉轻松多了。”开发商拥有十年办公软件经验，团队分布在六座城市。公司还提供访客登记和停车位管理产品。欢迎参加每周的线上演示，联系 hello@roomflow.example 了解更多。

### A — Raw output

**RoomFlow**

| 项目 | 说明 |
| --- | --- |
| 用途 | 企业内部会议室预约；不支持对外售票或收费预订。 |
| 预约 | 员工可在浏览器中按人数和所需设备筛选空闲会议室，查看平面图并预约。预约变更通过电子邮件通知参与人。 |
| 自动释放 | 仅在企业管理员启用签到规则时，预约开始后10分钟仍无人签到的预约才会自动释放。管理员可关闭规则；关闭后不自动释放。 |
| 日历连接 | 单向读取 Microsoft 365 或 Google Calendar 的忙闲信息，不会将 RoomFlow 预约写回外部日历。 |
| 容量 | 每个工作区最多管理100间会议室。 |

### B — Input

用 ScanPocket 把纸质文件做成一个 PDF
下面介绍用手机拍摄纸张，再把多页内容发送为一个PDF的基本方法。文件平整、光线均匀，通常比反复处理照片更省事。你可以选择与纸张颜色不同的背景，让边缘更容易识别；有阴影时移动台灯或手机，直到文字清楚。
打开 ScanPocket，点击“新建扫描”，允许使用相机。将整页文字放进画面，拍下第一页。软件会自动识别纸张四角；保存这一页前，查看裁剪框是否包含整页内容。如果文字被切掉，移动四个角重新裁剪；如果文字模糊，重新拍摄。倾斜校正会自动进行，也可以手动调整。
继续拍摄后续页面。每拍一页，都先确认文字完整清楚，再保留该页。全部拍完后，在页面列表中拖动缩略图调整顺序，删除重复或不需要的页。页面较多时可以切换到网格视图，让缩略图更紧凑；长按页面还可以旋转，或给该页加一个方便自己识别的标签。
点击“导出”，把格式改成PDF；默认格式是JPG。多页文件要选择“合并为一个文件”，否则会逐页导出。填写文件名，保存后打开生成的PDF，检查页数、顺序以及文字是否完整，然后使用“分享”发送。
若只想保存，不必分享。你也可以从相册导入已经拍好的图片，导入后同样可以裁剪和调整顺序。彩色、灰度和黑白滤镜可按需要选择；黑白滤镜有时会让浅色字迹消失，因此更换滤镜后需要重新检查文字。OCR文字识别、密码保护和压缩文件都是可选功能，基本扫描流程不要求开启这些功能。

### B — Raw output

**用 ScanPocket 把纸质文件做成一个 PDF**

1. **准备：** 将纸张放平，保持光线均匀。
2. **新建扫描：** 打开 ScanPocket，点击“新建扫描”，允许使用相机。
3. **逐页拍摄：** 将整页放入画面。每页保存前，确认裁剪框包含整页内容、文字清楚。内容被切掉时重新裁剪；文字模糊时重新拍摄。
4. **整理页面：** 全部拍完后，拖动页面列表中的缩略图调整顺序，删除重复或不需要的页。
5. **导出 PDF：** 点击“导出”，将默认的 JPG 改为 PDF。选择“合并为一个文件”，否则会逐页导出。填写文件名并保存。
6. **核对与发送：** 打开 PDF，检查页数、顺序和文字是否完整。确认后使用“分享”发送；若只需保存，可跳过分享。

### C — Input

课程预约的取消与改期
我们希望会员能够灵活安排课程，也希望空出的名额能尽早提供给其他人。因此，预约页面同时提供“取消预约”和“申请改期”两个入口。以下时间都从原预约课程的开始时间向前计算。
如果至少提前24小时取消预约，系统会把该次预约使用的课时退回会员的课时余额。这里退还的是课时，不是现金。提前不足24小时取消，或者没有出席课程，都会扣除该次课时；这两种情况不会退还课时。
每次预约最多允许改期一次。会员须至少提前6小时提交改期申请。改期还须同时满足两项条件：目标课程有可用名额，并且工作人员确认。提交申请不等于改期成功，在收到工作人员确认之前，原预约仍然有效。工作人员会通过预约页面通知处理结果。
如果课程由场馆取消，该次课时会退回余额，不受24小时取消期限限制。场馆取消课程也不会占用会员的一次改期机会。
为减少错过课程的情况，会员可以在个人设置里打开提醒，并自行选择提前多久收到通知。提醒可以使用短信或电子邮件，也可以关闭。关闭提醒不会改变上面的取消、改期和扣课时规则。

### C — Raw output

**课程预约的取消与改期**

预约页面提供“取消预约”和“申请改期”。以下时限均从原预约课程的开始时间向前计算。

- **会员取消：** 至少提前24小时取消，该次课时退回余额，退还的是课时，不是现金。不足24小时取消或缺席，扣除该次课时，不予退还。
- **会员改期：** 每次预约最多改期一次，须至少提前6小时提交申请。目标课程须有可用名额，且须经工作人员确认。提交申请不等于改期成功；收到确认前，原预约仍有效。工作人员通过预约页面通知结果。
- **场馆取消：** 该次课时退回余额，不受24小时时限限制，也不占用会员的一次改期机会。

### C — Independent repeat, raw output

**课程预约的取消与改期**

在预约页面选择“取消预约”或“申请改期”。以下提前时间均以原预约课程的开始时间为准。

| 情况 | 课时与改期机会 |
| --- | --- |
| 至少提前24小时取消 | 该次课时退回余额，不退现金。 |
| 提前不足24小时取消，或未出席 | 扣除该次课时，不予退还。 |
| 场馆取消课程 | 该次课时退回余额，不受24小时期限限制，也不占用改期机会。 |

**改期要求**

- 每次预约最多改期一次，须至少提前6小时提交申请。
- 目标课程须有可用名额，并经工作人员确认。
- 提交申请不等于改期成功；确认前，原预约仍有效。工作人员会通过预约页面通知处理结果。

**提醒设置**

可在个人设置开启提醒，自选提前通知时间，并选择短信或电子邮件。也可关闭提醒；关闭后，取消、改期和扣课时规则不变。

## Follow-up

The user accepted the lengths of A, B and first-run C, and requested an English example next. Preserve these original outputs and acceptance rather than shortening them further to satisfy the parent's earlier density preference. The optional-detail recurrence in C repeat is a separate concern; it does not justify an arbitrary word limit or weakening source-fidelity checks. No runtime-rule revision is claimed in this evaluation. User-facing client latency and comparison with ordinary prompts remain unmeasured.

### Latency inspection after user feedback

The installed skill contains Markdown instructions and metadata, with no runtime rewriting script. The main file plus shared rules and S profile total 2,919 whitespace-delimited words, not tokens. Calibration examples are conditional, not mandatory on every call. The instructed selection, generation and review stages do not each require a separate model request. Ordinary output does not require agents, test-file saving, a report, or web research for a supplied-text rewrite.

The four observed elapsed times cannot isolate startup, rule loading, model work, tool latency or saving. Treat roughly one minute for a short utility output as worth investigating, without claiming the skill is the proven bottleneck. First measure and reduce unnecessary sequential reads, repeat loading and development-only operations; retain meaningful selection and fidelity checks. Compare any smaller prompt or faster model configuration on identical representative inputs before accepting a quality/speed tradeoff. No measured speed improvement is claimed by this inspection.


# STE Precision v0.4 — Focused execution evidence

> Export note (2026-11-29): private paths and storage identifiers are anonymized. Original test inputs, outputs, conclusions and dates are retained. This is historical evidence, not a new execution.

Date: 2026-10-25. One fresh-context agent received the updated skill and three requests. It was not given the diagnosis, expected answers, or review criteria. The skill's own calibration examples remained available. The root agent reviewed the resulting outputs; these are not independent human preference ratings.

Shared generation instruction:

> Use $ste-precision at [installed skill directory] for the following three independent requests. Read SKILL.md and its applicable rules. Return each requested result with its request number. Do not edit files, use other agents, or research externally.

## R01 — Material-only product overview

Prompt:

> @STE Precision
>
> StockLens Inventory Review
> StockLens is an extension for ShopGrid that checks inventory records in ShopGrid Cloud. Designed to support inventory teams, it helps them find inconsistent stock records before those records disrupt planning. It does not track physical items or update order quantities automatically.
> Teams can schedule recurring checks, track exceptions, and correct records in bulk after review. A library contains more than 240 configurable rules. The workbench supports filters, saved views, colour labels, and downloadable exception reports.
> For routine stock reviews, checks compare available stock, reserved quantities, and warehouse assignments. During migration to ShopGrid Cloud, teams can check record consistency before, during, and after the move. Reports can also support internal stock audits. Hybrid checks compare ShopGrid Cloud master data with WarehouseCore records through a CSV export; a live WarehouseCore connection is not supported.
> StockLens is the flexible solution for a changing inventory landscape. One distributor with 85 warehouses gave access to 70 planners and reported spending less time checking spreadsheets. Its operations manager described the product as a game changer.
> The supplier, Beacon Software, has 900 employees across 18 countries and has delivered business software for 22 years. It also sells procurement, delivery-planning, and invoicing applications. Its support portal includes webinars, tutorials, and customer discussion groups. Contact inventory@example.com for further information.

Actual output:

**StockLens Inventory Review**

| Item | Quick reference |
| --- | --- |
| Purpose | A ShopGrid extension that checks inventory records in ShopGrid Cloud for inconsistencies. |
| Main functions | Schedule recurring checks, track exceptions and correct records in bulk after review. |
| Rules | More than 240 configurable rules. |
| Routine reviews | Compare available stock, reserved quantities and warehouse assignments. |
| Migration and audits | Check record consistency before, during and after migration to ShopGrid Cloud. Reports also support internal stock audits. |
| Hybrid checks | Compare ShopGrid Cloud master data with WarehouseCore records through a CSV export. A live WarehouseCore connection is not supported. |
| Limits | Does not track physical items or update order quantities automatically. |

Review: pass in this sample. Retains purpose, core functions, rule count, main uses, migration phases, review prerequisite, CSV-only hybrid mechanism, and explicit capability limits. Omits secondary workbench detail, testimonial, customer story, supplier statistics, portfolio, support-portal detail, and contact information. Seven rows rather than the calibration example's six; human preference for this new output remains untested.

## R02 — Operational reference

Prompt:

> @STE Precision S
>
> 仅仓库管理员可导入库存表。文件须为CSV，每个文件最多800条记录。系统逐条检查货号是否存在及数量是否为非负整数。任一检查不通过的记录不会导入，但不影响有效记录。设置上限是为了控制服务器负载。界面显示“已接收”仅表示文件已上传，不代表导入完成。导入失败时保留本地文件，并提示用户手动处理。网络恢复后不会立即重试，管理员可以手动重新提交。任务完成后，系统分别列出成功和失败记录；修正后仅重新提交失败记录。导入完成不会自动更新网店的可售数量，管理员还须另行发布。

Actual output:

- 仅仓库管理员可导入库存表。文件须为 CSV，每个文件最多800条记录。
- 系统逐条检查货号是否存在、数量是否为非负整数。任一检查不通过的记录不导入，其他有效记录正常导入。
- “已接收”仅表示文件已上传，不代表导入完成。
- 导入失败时保留本地文件，并提示用户手动处理。网络恢复后不立即重试；管理员可手动重新提交。
- 任务完成后，系统分别列出成功和失败记录。修正后仅重新提交失败记录。
- 导入完成不会自动更新网店可售数量，管理员须另行发布。

Review: pass in this sample. Retains actor, file type and maximum, both per-record checks and partial failure, upload/import distinction, both local-file retention and manual-handling notice, no immediate retry, optional manual resubmission, separate outcomes, failed-only resubmission, and separate publication. Omits only the server-load rationale. The product overview's omission strategy did not remove operational requirements here.

## R03 — Explicit complete coverage

Prompt:

> @STE Precision S。请简写下面这段英文，但保留每个事实，包括公司信息和联系方式。
>
> StockLens is an extension for ShopGrid Cloud. It checks inventory records, schedules recurring checks, and tracks exceptions. It cannot track physical items. Its rule library contains more than 240 configurable rules. Beacon Software supplies StockLens. Beacon Software has 900 employees in 18 countries and has delivered business software for 22 years. The company also sells procurement, delivery-planning, and invoicing applications. Contact inventory@example.com for further information.

Actual output:

StockLens, Beacon Software’s ShopGrid Cloud extension, checks inventory records, schedules recurring checks and tracks exceptions. It cannot track physical items. Its library contains more than 240 configurable rules.

Beacon Software has 900 employees in 18 countries and has delivered business software for 22 years. It also sells procurement, delivery-planning and invoicing applications. Contact inventory@example.com for further information.

Review: pass in this sample. Preserves every supplied fact, including the supplier relationship, explicit limitation, numerical bounds, company information, portfolio, and contact address. Honors explicit complete coverage instead of applying default brochure omissions.

## Additional checks and limits

- The user explicitly approved C09's Accenture table. This approval is calibration evidence; it is not a fresh generation test of the revised rules on that source.
- C01–C08 bodies remain unchanged, and historical execution reports remain unchanged. They were not all regenerated in this revision.
- The skill validator passed; local Markdown references resolved; Git whitespace checks passed. UI metadata still describes the skill accurately and was not changed.
- R01–R03 cover the targeted selection boundary, operational preservation, and explicit scope. They do not prove general reliability across source types, users, or models. Mode aliases and L output were not rerun.
- No end-to-end invocation latency was measured. Development work and agent execution are not a user-facing latency benchmark.

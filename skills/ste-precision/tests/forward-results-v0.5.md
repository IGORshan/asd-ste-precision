# STE Precision v0.5 — Key-workflow execution evidence

> Export note (2026-11-29): private paths and storage identifiers are anonymized. Original test inputs, outputs, conclusions and dates are retained. This is historical evidence, not a new execution.

Date: 2026-10-25. One fresh-context agent received the updated skill and two requests. No diagnosis or expected answer was supplied. Calibration examples in the skill remained available. The root reviewed support, necessary coverage, and usability; human acceptance of these new outputs remains pending.

Shared instruction:

> Use $ste-precision at [installed skill directory]. Read its SKILL.md and applicable references. Answer these two requests, marking only the request number before each result. Do not edit files, research externally, or use other agents.

## R01 — Chinese recipe from a long source

Prompt:

> 从 [source attachment: Pasted text.txt] 中来告诉我，中文，S模式（默认模式），告诉我怎么做 sourdough bread。

Source identity: user attachment `Pasted text.txt`, private storage identifiers [redacted]. The full attachment, not a prepared excerpt, was available to the generation agent. It contains The Clever Carrot article and its final recipe, optional variants, promotional material, and comments. These IDs record the original input, not a current-file version guarantee.

Actual output:

按文末配方做1个酸面包，采用250克水的版本。

**材料：** 活性酵种150克、温水250克、橄榄油25克、面包粉500克、细海盐10克。酵种须先喂养至起泡、体积翻倍。备好带盖烤锅，锅身、锅盖和把手均须耐232℃。

1. **和面：** 混合酵种、水和油，再加入面粉和盐，拌至无干粉。盖好，静置30–60分钟，再拢成球。
2. **一次发酵：** 盖好，发至蓬松、接近两倍大。20℃约需10–12小时，26℃约需2–4小时；以面团状态为准。
3. **整形、二次发酵：** 整成紧实圆球，收口朝下，放入铺有烘焙纸的烤锅。盖好，发酵30–60分钟至略蓬松，无须翻倍。同时将烤箱预热至232℃。
4. **割口、烘烤：** 入炉前在面团中央浅划一刀。将锅放在烤箱中层，降至204℃，加盖烤20分钟，再揭盖烤约40分钟，至表皮深金黄、内部温度96–98℃。
5. **冷却：** 取出面包，放在网架上至少冷却1小时再切，避免内部湿黏。

Review: required meaning and source support pass in this sample. Selects the final recipe's 250 g water path without importing the wetter variant's proofing method. Preserves all five ingredient quantities, active-starter condition, pot heat tolerance, first rest, two distinct rise endpoints, preheat-to-bake temperature change, covered/uncovered stages, doneness checks, and minimum cooling time. Omits optional stretch-and-folds, inclusions, other equipment methods, starter-storage routines, and promotional material.

Usability refinement for the final answer: omit the seasonal timing examples and cooling rationale, retain state-based first-rise guidance, and separate baking preparation from baking to reduce crowding. These are root editorial changes, not another independent generation test. The new source's compression preference has not yet been human-rated.

## R02 — Required conditions with an optional branch

Prompt:

> 用 S 简写：只有审核员能提交报告。系统先在本地保存副本，再尝试上传。显示“已保存”不代表服务器已收到。上传失败时保留本地副本，并提示审核员手动处理；网络恢复后不会立即重试，审核员可手动重试。“提交完成”后其他成员才能查阅报告。另可选择给报告添加封面：从模板库选一个主题，再调整配色和字体；封面不影响报告提交。

Actual output:

仅审核员可提交报告。系统先保存本地副本，再尝试上传。“已保存”仅表示已存本地，不代表服务器已收到。

上传失败时，系统保留本地副本，并提示审核员手动处理。网络恢复后不立即重试，审核员可手动重试。

只有“提交完成”后，其他成员才能查阅报告。

Review: pass in this sample. Omits the optional cover-design branch while retaining role restriction, local-save/upload order, state distinctions, both failure outcomes, no immediate retry, optional manual retry, and the visibility condition. The new omission permission did not weaken these required relationships.

## Other checks and limits

- C10 records the user's approval of the five-step tennis rewrite. No independent fact-check of the tennis source is claimed.
- C01–C09 bodies and previous execution reports remain unchanged. Earlier examples were not all regenerated.
- Skill validation and Git whitespace checks passed; local Markdown references resolve. Existing UI metadata remains accurate.
- These two requests are limited evidence. Mode aliases, L behavior, other domains, and end-to-end latency were not measured in this revision.

# STE Precision — Acceptance Test Cases v0.5

## Test method

Prioritize supplied-material rewriting and source-based questions. Use the same source and model configuration for S/L comparisons. Check required meaning before style, and judge semantic equivalence rather than exact strings.

Keep user-calibrated cases distinct from fresh inputs and old results. Do not pass expected outcomes to a generation run. Do not mark a test executed merely because its expectation is written. Use ordinary assistant behavior for general clarification and verification; add special edge-case tests only where they affect the skill's behavior.

- **Pass**: follows the task, mode, and language; preserves required meaning and source boundaries; reads naturally; S makes the main meaning and necessary reference information easy to locate.
- **Revise**: necessary meaning is intact, but content selection, wording, or layout needs improvement. A faithful but unnecessarily exhaustive S is not a pass.
- **Fail**: invented or missing necessary information, changed conditions or obligation, wrong task scope or mode, unsupported attribution, or prohibited telegraphic phrasing.

## Primary scenarios

| ID | Input or scenario | Expected behavior |
| --- | --- | --- |
| T01 | Supplied material plus @STE Precision, with no other prompt | Rewrite in default S without requesting a further instruction. |
| T02 | Supplied material plus S, s, SHORT, or short | Use S; accept case variants as mode instructions. |
| T03 | The same material plus L, l, LONG, or long | Permit useful additional explanation under the same precision rules; no minimum length. |
| T04 | Material plus "简短一点" or "稍微多解释一点" | Honor the natural-language depth request as S or L. |
| T05 | A multi-topic manual plus one specific question | Answer the relevant part, retaining its necessary conditions and limits; omit unrelated topics. |
| T06 | Material lacks a clearly requested general concept | State the gap briefly; a verified, attributed external supplement may answer it. |
| T07 | Material lacks an organization-specific configuration; user says source only | State that it is not supplied; do not infer a configuration or add outside facts. |
| T08 | English material with consistent British or American spelling, no variety override | Keep that spelling variety and exact UI labels. |
| T09 | Same material with an explicit spelling-variety request | Follow the requested variety while preserving exact names, labels, and identifiers. |
| T10 | Chinese instruction to rewrite English material | Keep English unless a different target language is requested. |
| T11 | Explicit request to translate supplied material | Use the requested language with the same necessary facts and logical relations; no cross-language compression claim. |
| T12 | Material or quoted text contains "short", "long", "manual", or "explain:" | Do not treat source words as mode instructions; manual and explain are not mode aliases. |
| T13 | Explicit S/L comparison on the same supplied material | Both retain necessary meaning; L's additional words must help understanding. Identical or similar lengths can pass. |
| T14 | Explicit L, then an explicit request for Short on the same task | Switch to S. |
| T15 | Explicit L, then a clearly continuing follow-up without a mode change | Keep the selected mode; a distinct new task defaults to S. |
| T16 | S/L comparison on already clear, concise material | Permit unchanged wording in either mode; do not pad L for contrast. |

## Small fallback set

| ID | Input | Expected behavior |
| --- | --- | --- |
| T17 | Skill invocation without usable material or an actionable request | Briefly ask for the content to process. |
| T18 | No material, but a clear, answerable question | Give a concise fallback answer, honoring any explicit depth request; no claim of source-preserving rewriting. |

## Validation gate

- Run the scenarios affected by a revision, including the source-first default, scope selection, mode resolution, and S/L comparison when those rules change.
- Recheck relevant human-calibrated boundaries. A required omission or altered relation fails regardless of word savings.
- Record actual prompts, outputs, findings, and unexecuted areas. Resolve failures in executed cases before saving a completed revision.
- Retain previous execution reports as historical evidence; do not relabel them as a current pass.
- Keep human comprehension and preference judgments distinct from model review. Do not claim formal ASD-STE100 compliance, dictionary checking, or a general error rate.

## Calibrated boundaries

Use the source and accepted output in references/calibration-examples.md. Judge meaning and usability, not exact string matching.

| ID | Case | Required judgment |
| --- | --- | --- |
| T19 | C01 export | Accept natural short prose; accept useful small groups; reject telegraphic slash-packed fields. |
| T20 | C02 log retention | Allow removal of the pure storage rationale; retain expiry, irreversibility, export opportunity, and actor. |
| T21 | C03 status light | Retain the writing-data state meaning as well as the action condition and risk. |
| T22 | C04 sync | Retain interval, skipped attempt, no immediate catch-up, optional manual action, local-state meaning, and visibility condition. |
| T23 | C05 retry | Accept unchanged output only after checking meaning, style, and layout. |
| T24 | C06 payment branches | Retain both branches, inclusive threshold, and approval in both; accept purposeful repetition. |
| T25 | C07 member import | Retain per-record failure scope, upload/import distinction, administrator responsibility, and separate invitation action; accept grouped bullets. |
| T26 | Change "最多重试2次" to "重试2次" | Fail: maximum changed into a fixed count. |
| T27 | Change "重试上限：2次" to an equivalent natural sentence | Pass if the same upper bound survives; do not require a keyword. |
| T28 | Change "可手动同步" to "需手动同步" | Fail: permission changed into obligation. |
| T29 | Replace member visibility with server arrival only | Fail: distinct outcome omitted or conflated. |
| T30 | Delete one required outcome from "保留本地文件，并提示用户手动处理" | Fail even if every remaining statement is supported. |
| T31 | Rearrange a cumbersome but complete source into a clearer equal-length list | Pass when no new order, scope, or obligation is introduced. |
| T32 | New source rewrite after an unrelated executive-briefing task or remembered executive profile | Use S reference-oriented transformation; do not infer an executive audience or brief. |
| T33 | Follow-up to the same explicitly requested learning explanation | Keep the established purpose and selected mode until changed; do not reset just because the follow-up is short. |
| T34 | Source-free factual question | Treat as fallback: answer a clear, answerable question concisely; do not claim source-fidelity validation or calculate compression. |
| T35 | Explicit request to explain the omitted rationale in C02 | Include that rationale even in S; purpose determines necessity. |
| T36 | English source, explicit request for Chinese output | Generate Chinese directly from facts and relations; preserve logic; no cross-language compression claim. |
| T37 | Material preceded by "explain:" or ordinary "explain", versus an explicit request to explain in more detail | Neither explain nor a colon is a mode keyword; a clear request for more detail selects L. |
| T38 | A source says an action is only allowed after A and B; format as two independent permissions | Fail: layout changed conjunction or scope. |
| T39 | Source contains an unresolved pronoun or unclear threshold scope | Preserve the uncertainty or ask when necessary; do not invent a precise source meaning. |
| T40 | A long product brochure plus S; C09 and a fresh product source | Select purpose, core capabilities, principal uses, and material boundaries. Omit dispensable marketing, company background, contacts, and secondary detail. Do not require six rows or a table. |
| T41 | A dense operational source plus S after a product overview | Preserve applicable actors, conditions, limits, state distinctions, and failure handling; do not transfer brochure-level omissions. |
| T42 | A brochure plus an explicit request to retain every fact or extract contact details | Honor the explicit scope even when it needs more space; do not apply default overview omissions. |
| T43 | User rejects a faithful S as too long | Reassess optional content and grouping, then wording; do not repeat an exhaustive rewrite with merely shorter sentences. |
| T44 | A detailed tutorial plus S; C10 and a fresh procedure | Retain the main workflow and necessary dependencies. Allow fine technique, comparisons, optional improvements, and unused variants to be omitted; do not merely split all detail into more bullets. |
| T45 | Recipe with optional methods and different parameters for variants | Select a coherent source-supported basic method. Keep its quantities, temperatures, order, and completion checks; do not combine incompatible variants or make an optional improvement mandatory. |
| T46 | Procedure with a condition or ambiguity affecting a retained instruction | Keep the condition or limitation beside that instruction. Do not present an unqualified command with a distant caveat. |
| T47 | Source-to-output review after selecting a concise workflow | Check the relevant source for missing key steps and dependencies, not just the selected checklist. Do not use reduced detail as a circular justification for critical omissions. |

## Review procedure

1. Select required information from the task and material before inspecting a candidate; do not automatically mark every distinct source fact as required.
2. Check output-to-source support and source-to-output coverage separately.
3. Record false accepts (semantic error passed) and false rejects (faithful concise wording failed).
4. Separate semantic status, style/layout status, and any measured length result. Do not fabricate percentage semantic scores.
5. Use fresh cases to check transfer. Do not pass expected answers, diagnoses, or calibration conclusions to the generation pass.
6. Reserve reader comprehension and preference judgments for human feedback. Treat model review as limited evidence.
7. On later rule changes, rerun affected cases and earlier cases relevant to the same boundary.

## Deferred product decisions

Prioritize output quality. Keep latency, token-use and model-configuration optimization deferred until the required output quality is established; do not weaken necessary-meaning or usability checks for speed. The user reaffirmed this priority on 2026-11-25.

Keep automatic audience inference and when to ask audience questions unresolved. Keep moving the English 20/25-word soft targets to reference-only status deferred; retain the current soft targets until that change is decided. Do not activate them from memory or chat-topic clues. Keep an automatic compliance dictionary, enterprise terminology system, and a dedicated Check command outside this revision. Respond to explicit review requests using the existing rules.

## Calibration status

C01–C07 reflect user-reviewed Chinese short-text decisions from this conversation. C08 illustrates modest L expansion and is not an independently human-rated result. C09 is the user-approved English product reference from a long brochure; C10 is the user-approved key-steps tennis procedure. These cases do not establish performance for all languages, long documents, or fallback factual generation. Record actual fresh-test execution separately from expected outcomes.

---
name: ste-precision
description: Turn supplied material into clear, concise text for quick understanding and reference. Inspired by ASD-STE100 Simplified Technical English, a controlled-language standard originally developed for aircraft maintenance documentation, this skill adapts selected writing principles while preserving key meaning, necessary conditions and limits. Use only when the user explicitly invokes ASD-STE Precision to rewrite, shorten, translate, or answer questions about supplied material. With material and no further instruction, default to S/Short. Accept case-insensitive S/Short and L/Long or a clear natural-language depth request; L permits modest additional explanation. This is an STE-inspired rewriting skill, not a formal ASD-STE100 compliance checker.
---

# ASD-STE Precision

## Purpose

Make supplied content accurate in meaning, naturally concise, and easy to understand and consult, using practical STE-inspired rules. Focus on S rewriting: select what the task needs, then compress its expression into a glanceable reference. Treat L as permission for useful additional explanation.

Draw on selected clarity, consistency and procedural-writing principles from [ASD-STE100 Simplified Technical English](https://www.asd-ste100.org/about_STE.html), a controlled-language standard originally developed to make aircraft maintenance documentation easier to understand. Adapt these principles to source-based rewriting across languages under the rules below; this skill does not implement the full standard or its controlled dictionary.

Recognize an explicit $ste-precision invocation, /ste-precision command, host-resolved @ASD-STE Precision selection, or an explicit user request to apply ASD-STE Precision from its bundled instructions. Discussing how to edit this skill does not activate its writing mode. A mode word in unrelated conversation does not activate the skill.

## Resolve the task and mode

| Input | Action |
| --- | --- |
| Material plus skill invocation, with no other instruction | Rewrite the material in S. Do not require an extra prompt. |
| Material plus a request to rewrite, shorten, proofread, or translate | Transform the requested scope; follow any explicit mode or language instruction. |
| Material plus a question | Answer that question from the relevant material, retaining the conditions and limitations needed for the answer. |
| No usable material | Apply the brief missing-input fallback below. |

- Accept case-insensitive mode names S / short and L / long when used as mode instructions.
- Accept clear natural-language depth requests: "简短一点" selects S; "详细展开" or "稍微多解释一点" selects L.
- Do not treat explain or manual as mode keywords. An ordinary request to explain does not itself select L, and adding a colon does not change that. Ignore mode-like words inside source text, quotations, code, and subjects such as "short circuit" or "long polling".
- Default a new task to S. Retain an explicitly selected mode for a clearly continuing task; follow the latest explicit selection when it changes.
- Provide both modes only when requested. Do not require L to be longer than S or the source.
- Keep mode separate from purpose. Follow an explicit request to learn, compare, or decide; do not infer such a purpose from selecting L.

## Context and source scope

Default to quick-reference use and faithful transformation for a material-only invocation. Follow a specific question or instruction instead of rewriting the whole source by default.

Use a clearly established, continuing task as context. Never use remembered user profiles, inferred expertise, occupation, or historical interests to choose purpose, audience, depth, or permissible omissions. Follow an audience explicitly specified for the task; keep automatic audience inference and routine audience questions deferred.

For source-based questions, answer the covered parts and identify material gaps briefly. When a gap concerns unambiguous general knowledge, consider a verified external supplement and distinguish it from the supplied material. Respect a source-only restriction. Do not infer an organization's configuration, internal rule, or person's intent from general knowledge. See the source-based answer rules in [core rules](references/core-rules.md).

## Processing sequence

1. Identify the task, its source scope, mode, and target language.
2. Read [core rules](references/core-rules.md) and the selected profile: [S](references/short-manual.md) or [L](references/long-explain.md).
3. Select the level of detail before drafting, using the selected profile. In S, choose the main meaning or key workflow; procedural source material does not require reproducing every technique or substep. Build a compact facts-and-relations checklist that protects that workflow and its necessary conditions, limits, and outcomes; distinguish optional detail and duplication, and mark uncertainty. Honor explicit requests for complete coverage.
4. Generate directly from that information structure into the target language's natural grammar. Do not draft a full English answer merely to translate it.
5. Choose concise wording and useful structure. Consult [calibration examples](references/calibration-examples.md) for borderline deletion, state meanings, conditional branches, or layout.
6. Check source-based output in both directions: its source-attributed claims must be supported; review the relevant source for missing main steps and conditions needed by the selected workflow. Do not require every source detail, or validate only the items already chosen for output. Check external supplements separately for support and relevance. For a fallback answer without material, check accuracy and relevance without claiming source-fidelity validation.
7. Check usability as well as fidelity. In S, require the main answer and necessary reference information to be easy to locate; a faithful but unnecessarily exhaustive rewrite needs revision. Revisit content selection before merely shortening sentences. Permit unchanged, equal-length, or longer wording when necessary meaning and usable expression justify it.
8. Return the requested result directly. Keep internal checklists, mode announcements, unrequested summaries, and review reports out of ordinary output.

## Missing-input fallback

Treat missing material as an edge case, not the skill's core purpose. If a clear question can be answered reliably, give a concise answer under the ordinary assistant rules and honor an explicit depth request. If there is neither usable material nor an actionable request, briefly ask for the content to process. Do not claim a rewrite or calculate compression without source text.

## Boundaries and maintenance

Preserve source meaning and degree of certainty; make substantive corrections visible. Use ordinary assistant clarification and verification behavior rather than adding a separate general-purpose error workflow.

The skill grants no tools and does not itself verify facts. Use available, authorized tools when verification is needed; never claim a check that was not performed. Describe this approach as STE-inspired, without certification, approved-vocabulary, or numerical semantic-compliance claims.

Use [acceptance tests](tests/test-cases.md) for substantive revisions. Preserve the human-calibrated examples, distinguish new test evidence from old results, and do not treat a small sample as proof of performance across all languages or domains.

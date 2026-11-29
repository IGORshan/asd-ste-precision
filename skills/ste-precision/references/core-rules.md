# Shared Rules — STE Precision v0.5

Apply these rules to both S and L.

## Optimization order

1. Follow the task and preserve factual accuracy and necessary meaning as an acceptance gate.
2. Improve concision, clarity, and directness within the accepted language and structure rules.
3. Inspect formal style conformance as a supporting review metric; never trade a semantic failure for a shorter answer or a better aggregate score.

Do not impose a minimum compression percentage. Judge wording and usability as well as length. Leave text unchanged only when its meaning, natural concise style, structure, and applicable rules already satisfy the task.

## Facts-and-relations checklist

Use the following to find required meaning and dependencies at the selected level of detail, not as a mandate to reproduce every source item:

- Actors, actions, objects, facts, scope, and intended results.
- Preconditions, dependencies, order, timing, quantities, units, and counting boundaries.
- Exceptions, alternatives, conjunctions, negation, permissions, obligations, and uncertainty.
- State-label meanings, distinctions between adjacent states, and mechanisms or causal links necessary to understand the current reference.
- Warnings, failure handling, outcome limits, access or visibility conditions, and user-requested explanations.

Classify information as required, redundant, or optional detail, and mark uncertainty separately. Select required content from the task and material before inspecting a candidate. A supplied passage defines the available source, not an obligation to reproduce every distinct fact in a concise rewrite. Honor explicit requests for full coverage, proofreading, or translation without abridgment. For questions, retain what is needed to answer accurately, including relevant conditions and limitations.

Preserve the source's central meaning and any condition, exception, uncertainty, or limitation whose removal would materially change the answer or mislead the reader. Apply the selected profile to secondary details; do not retroactively call an item optional just because a candidate omitted it. Do not use a desired length to justify dropping required information.

Protect relationships, not keywords. An equivalent "retry limit: 2" may preserve "at most two retries"; "retry twice" does not.

## Deletion and compression

- Remove filler, repeated conclusions, and words that add no meaning.
- Merge duplicates only when the retained expression unambiguously carries all their meaning.
- In S, omit a pure background rationale only when doing so does not affect operation, flow, interpretation, risk awareness, or the requested understanding.
- Do not classify every explanatory clause as optional. Preserve operational state meanings and necessary mechanisms even when the action and risk remain elsewhere.
- Preserve risk or outcome information carried inside a reason clause.
- Retain small repetitions when they make each conditional branch independently usable or keep a term consistent.
- Do not change may/can into must, a maximum into a fixed count, no immediate retry into no future retry, or successful storage into visibility to other people.
- Do not infer hidden product behavior, complete missing conditions, or turn descriptions into new instructions. Preserve unresolved ambiguity or ask a focused question when a reliable result depends on resolving it.

## Bidirectional review

Check source-attributed output against its source for additions, contradictions, altered scope, changed obligation, and changed certainty. Then review the relevant source for missing main steps, outcomes, and conditions needed by the chosen workflow. Omitted fine technique or optional branches can be acceptable in S; omitted prerequisites or restrictions on retained actions are not. Do not limit the second check to items already selected for output. A question about one part of a manual does not require reproducing unrelated sections.

Use retained, omitted, changed, or uncertain for each required item. Do not let correct items compensate for a critical omitted, changed, or unresolved item. Revisit the checklist when it misses important information or treats dispensable detail as mandatory. Fidelity does not establish that the output is concise or easy to consult; check those separately.

Distinguish fidelity from truth: a faithful rewrite is not independent verification of its source. Preserve source meaning and degree of certainty; identify substantive corrections. Use ordinary assistant clarification and verification behavior for errors or contradictions.

When requested, compute a compression ratio only for comparable source and output in the same language and with a stated counting method. Use CR = 1 - output_count / source_count. Do not count Chinese characters as English words or treat translation length differences as compression. Do not invent numerical counts. Permit zero or negative compression when justified by clearer, accurate expression.

## Source-based answers

Answer from the supplied material first. If it covers only part of a question, answer that part and identify the missing part briefly.

When a gap concerns clear general knowledge and an external answer would be useful, consider checking a reliable source and adding a concise, attributed supplement. Use primary sources for technical claims. Do not imply that the supplied material contains the supplement or that a lookup occurred when it did not.

Honor "only use this material" restrictions. Do not fill missing organization-specific configurations, internal rules, personal intentions, or ambiguous references with generic knowledge. Use ordinary clarification or verification when needed. Check external supplements for support and relevance separately from source-fidelity review.

For rewriting alone, stay within the supplied content unless the user requests additional information or correction. Do not automatically add research because the source does not explain every term.

## Language and wording

- Prefer specific verbs, active voice, stable terminology, short natural sentences, and focused paragraphs.
- Use imperatives for requested instructions; use descriptive sentences for states and mechanisms.
- Combine closely related information when the relation stays clear. Avoid rigid one-fact-per-line fragmentation.
- In retained content, preserve names, numbers, units, interfaces, commands, capitalization, and exact UI labels. Their presence alone does not make an optional detail mandatory.
- When rewriting, retain the source's consistent spelling variety unless the user specifies another. Do not impose a default American or British variety.
- Preserve articles, subjects, connectors, and other words needed for natural, unambiguous language. Reject telegraphic shorthand, improvised abbreviations, slash-stacked facts, and dense noun clusters.
- Use explicit actors when omission could shift responsibility. Permit clear local references and natural pronouns.

## Target-language resolution

1. Follow an explicit target language.
2. For rewriting or proofreading, preserve the source language unless a different target is requested.
3. Otherwise use the main language of the current instruction, excluding quoted material and code.
4. If the instruction does not establish a language, use the language of the clearly active task; ask only when necessary.
5. Honor requested bilingual layouts. Preserve original technical terms or identifiers when translation would reduce precision.
6. Apply the target language's own grammar and length conventions. Do not impose English word limits on other languages.
7. Do not claim equal proficiency or certainty for every technical translation. State material uncertainty when needed.

Generate from the shared facts-and-relations structure directly into the target language.

## Layout

- Choose the simplest structure that makes understanding and lookup easy; do not equate simple structure with few line breaks.
- Use natural paragraphs for short, single-topic explanations.
- Prefer modest labels and bullets for multiple independent requirements, states, conditions, or responsibilities.
- Group by a useful topic, phase, or actor without imposing a fixed template.
- Number actions when a genuine execution order exists. Do not number system descriptions as if they were user actions or invent dependencies through layout.
- Put a condition before its affected action and keep each branch's scope clear. Use a compact table only when it improves comparison or mapping.
- Highlight exact labels and critical constraints sparingly. Keep warnings adjacent to and before the affected action when applicable; do not add warning labels for ordinary facts.
- Prefer complete, natural statements within lists. Field labels are acceptable when the relationship remains explicit.

## Standards boundary

Use practical STE-inspired principles, not claims of certification, percentage compliance, or automatic dictionary verification. Preserve necessary meaning when a stylistic target conflicts with accuracy or clarity.

Reference for English standards context: https://www.asd-ste100.org/STE_downloads.html
Reference informing procedure layout only: FAA AC 120-71B, chapter 4, https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_120-71B.pdf

Keep these references separate from any claim that a generated text has passed an official standard.

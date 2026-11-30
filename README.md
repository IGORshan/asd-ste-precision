# ASD-STE Precision

**English** · [简体中文](README_zh_CN.md)

**Summarize and format text of any length, style or subject to help AI users grasp the main ideas and essential details faster.**

ASD-STE Precision is a set of writing instructions for AI assistants. It draws on selected principles from [ASD-STE100 Simplified Technical English](#where-asd-ste100-comes-from), a technical-writing standard developed for aircraft maintenance documentation. It aims to make everyday reading with AI easier by reducing repetition, lengthy introductions and awkward phrasing so the main points are easier to understand.

The skill gives the model rules for selecting content and expressing it clearly. These guide its analysis of the material and how it organizes the result. The model can omit optional details that the task does not need, while preserving the original meaning, essential information and necessary conditions.

The skill will continue to improve through feedback from actual use. Example-based calibration and testing will help refine what it keeps, what it leaves out and how clearly and faithfully it expresses the source.

[See an example](#a-before-and-after-example) · [Get started](#get-started) · [Why use a skill?](#why-not-just-use-a-good-prompt) · [Where STE comes from](#where-asd-ste100-comes-from) · [License](#license)

## A before-and-after example

An assistant gives a long answer to this question:

> What is the KV cache, and why does it become a bottleneck in LLM inference?

You ask it to shorten the answer using `$ste-precision S`.

### Original

> The KV cache, short for key–value cache, is a mechanism used during autoregressive language model inference to avoid repeating work when generating a response token by token. In a transformer’s attention layers, each token produces key and value vectors that later tokens use to access information from the preceding context. Because those earlier vectors do not change as new tokens are generated in a causal transformer, the model can retain and reuse them instead of calculating them again at every step. The prompt-processing stage initially populates this cache, and subsequent generation steps add entries as the sequence grows. This makes generation more efficient, but it also creates a memory requirement that grows with the amount of context being retained. For a standard full-attention model with a fixed cache precision, longer sequences require more cache memory, and serving more sequences simultaneously increases the total demand further. Unlike model weights, which can be shared across requests, cached attention states depend on the tokens in each sequence, although compatible requests with identical prefixes can sometimes share cached entries. This means that a model’s weights fitting on a GPU does not necessarily imply that the GPU can also support long conversations or many concurrent users. There is also a bandwidth issue: each new token still needs to attend to the retained keys and values, so caching avoids recomputation without eliminating the cost of reading and using that information. As context grows, this work can slow generation even before memory capacity is exhausted. Techniques such as paged cache allocation reduce wasted memory, while cache quantization reduces storage precision and CPU offloading moves some data out of GPU memory. These approaches address different costs: paging does not remove the underlying cache data, quantization can affect accuracy, and offloading introduces transfer overhead.

### Output

> **The KV cache saves earlier tokens’ attention keys and values so an LLM can reuse them during generation.** Prompt processing builds the cache; generation extends it.
>
> It can create two bottlenecks:
>
> - **Memory capacity:** For full attention at fixed precision, longer contexts and more concurrent sequences require more cache memory. Model weights fitting on a GPU does not guarantee enough room for the cache. Compatible requests may share identical prefixes.
> - **Memory bandwidth:** Each new token still reads and attends to cached data. Longer contexts can slow generation before memory runs out.
>
> **The fixes have limits:** paging reduces wasted allocation; quantization saves memory but can affect accuracy; CPU offloading saves GPU memory but adds transfer overhead.

---

<details>
<summary>Example notes and references</summary>

The shorter version makes the main points easier to find while retaining the conditions needed to avoid confusion.

**What the shorter version keeps**

| Key condition | How it survives |
| --- | --- |
| Caching avoids repeated computation, not all attention work | Reusing cached data still requires reading and attending to it. |
| Cache growth depends on the attention setup | “Full attention at fixed precision” keeps the scope explicit. |
| Capacity and bandwidth are different limits | Running out of memory stays separate from slower generation. |
| Prefix sharing is conditional | Requests must be compatible and share an identical prefix. |
| Each optimization has a different effect or tradeoff | Paging reduces allocation waste; quantization can affect accuracy; offloading adds transfer overhead. |

Technical references: [Hugging Face caching](https://huggingface.co/docs/transformers/en/cache_explanation), [cache strategies](https://huggingface.co/docs/transformers/en/kv_cache), and [vLLM PagedAttention](https://vllm-project.github.io/2023/06/20/vllm.html).

</details>

## Why not just use a good prompt?

A good prompt can produce similar results. ASD-STE Precision combines clarity principles from aircraft technical writing with rules for selecting content, preserving conditions, and reviewing the result. We use calibrated examples and targeted tests to check which cuts help understanding and which change the meaning. The value is in reducing the work of repeatedly designing instructions and giving improvements a clear basis. Whether it outperforms a simpler prompt needs to be tested through comparisons.

It may help with:

- **Less repetition.** You do not have to explain “keep it short, but preserve the limits” every time.
- **Clearer content choices.** Define which details can be omitted and which conditions must stay.
- **More consistent behavior.** Use consistent rules to reduce swings between excessive compression and repeating the entire source. This still needs testing across repeated runs.
- **Reusable corrections.** Turn mistakes corrected during use into rules and examples for future tasks.

These are design goals, not a guarantee that every output will outperform a plain prompt. Comparisons should use a clear, carefully written prompt.

## What you can ask it to do

| Your task | Intended result |
| --- | --- |
| “Make this product description easier to scan.” | A compact overview of its purpose, main capabilities and limits. |
| “Give me the key steps from this tutorial.” | A usable main workflow with its necessary prerequisites and checks. |
| “Rewrite this policy clearly.” | Clear wording that preserves permissions, exceptions and thresholds. |
| “Translate this into Chinese.” | Natural Chinese that preserves the required facts and relationships. |
| “According to this document, when can I retry?” | An answer to that question, with the relevant conditions. |

- **S / Short is the default:** select the necessary content, then make it concise and easy to consult.
- **L / Long:** retain more relevant background, reasons and details, with additional explanation where it helps understanding. Length depends on what the task needs.
- Ask explicitly to **keep every fact** when complete coverage matters. Otherwise, S may omit secondary detail that the task does not need.
- Rewriting keeps the source language unless you request another. A question follows the language rules for the current instruction.

The skill first identifies the task, selects the necessary facts and relationships, writes the result, then checks both support and coverage against the source. That review is a model instruction, not an independent fact-check. It does not require a fixed compression ratio and may leave already-clear text unchanged.

## Get started

For a first installation, you can let an agent handle setup without reading the maintenance guide. The agent needs file access and permission to run commands in the target environment. Tell it which assistant and project to use, for example:

> Install ASD-STE Precision from https://github.com/IGORshan/asd-ste-precision for Codex in `/absolute/path/to/your-project`. Follow the repository's installation instructions, run the package check, and check that I can invoke the skill.

For manual setup, use a host that supports local skills, an existing project directory, and Python 3.9 or later for the installer. Download this repository or clone it:

```sh
git clone https://github.com/IGORshan/asd-ste-precision.git
cd asd-ste-precision
```

Run the commands below from this repository's root. Replace the example project path with your own.

### Codex

```sh
python3 -B scripts/prepare_install.py --platform codex --project "/absolute/path/to/your-project"
```

This copies the complete skill into your project's `.agents/skills/ste-precision/`. Open that project in Codex and explicitly invoke:

```text
$ste-precision S
Rewrite this notice:
Only administrators can export records. Each export contains at most 500 records.
Attachments are excluded. The download link expires 24 hours after generation.
After expiry, an administrator must generate a new export.
```

### Claude Code

```sh
python3 -B scripts/prepare_install.py --platform claude --project "/absolute/path/to/your-project"
```

This copies the skill into `.claude/skills/ste-precision/` and adds Claude's explicit-invocation setting. Open that project in Claude Code and use:

```text
/ste-precision L
Explain this notice using only the supplied material:
Drafts remain editable after submission, but edits do not change the submitted copy.
A reviewer must return the submission before its author can replace that copy.
```

The installer prepares files; confirm discovery and invocation in your actual host. It refuses to overwrite an existing installation. See [updating and removing an installation](docs/MAINTENANCE.md#update-an-installed-copy) for a backup-first procedure.

### Other assistants

Give a file-capable assistant the complete [skill directory](skills/ste-precision/) and explicitly ask it to apply `SKILL.md` and its applicable references. For plain chat, supply those files through the host's attachment or context mechanism. Loading `SKILL.md` alone is insufficient: the shared rules and selected S/L profile are also needed. Automatic discovery depends on the host.

## Where ASD-STE100 comes from

**ASD-STE100 Simplified Technical English is a technical-writing standard built around controlled English.** It grew out of the need to make aircraft maintenance instructions understandable to readers with different English-language backgrounds. Its first release appeared in 1986 as AECMA Simplified English. It is maintained by the ASD Simplified Technical English Maintenance Group (STEMG). See the [official history and explanation](https://www.asd-ste100.org/about_STE.html) and [maintenance group](https://www.asd-ste100.org/ASD_STEMG.html).

The standard combines **writing rules and a controlled dictionary** to reduce ambiguity in wording and sentence structure. This project borrows selected principles—clear actions, consistent terms, natural short sentences, and explicit conditions—and adapts them to AI-assisted rewriting, including Chinese.

ASD-STE Precision is an independent project. It does not implement the full standard or its dictionary, certify compliance, or make Chinese output “ASD-STE100 compliant.” The standard's name explains the inspiration; the bundled skill rules define this project's behavior.

## Verification and limits

Skill rules: **0.5.1** · Repository package: **0.5.1-export.3**.

Installation-file tests and historical example outputs are available. Actual discovery and fresh model execution in Codex CLI and Claude Code remain unverified for this package. Historical results do not establish reliability across models, languages or domains. Review outputs before relying on them where an omitted condition could matter.

To check an untouched checkout or extracted source package:

```sh
python3 -B scripts/verify_package.py
python3 -B -m unittest discover -s tests -v
```

The first command checks file inventory and hashes, not writing quality. The tests cover packaging, installation, and the development checkers using editorial fixtures. They do not invoke a model or establish rewriting quality. Keep generated files and local installations outside the source package when verifying it.

[Validation records](docs/VALIDATION.md) · [Platform details](docs/PORTABILITY.md) · [Behavioral acceptance cases](skills/ste-precision/tests/test-cases.md)

## Contributing and maintenance

Maintain the rules in `skills/ste-precision/`; keep the two README versions aligned. After intentional edits, follow the [maintenance guide](docs/MAINTENANCE.md) to review changes, regenerate the file manifest, and check a clean release snapshot. Changes to rewriting behavior also need relevant acceptance cases and recorded outputs.

[Development checks](docs/CHECKING.md) can inspect saved Chinese and English rewrites and compare batches of outputs. They identify issues for review; they do not certify that all necessary meaning survived. Normal skill use does not run these tools automatically.

[Source and attribution](docs/PROVENANCE.md)

## License

[MIT](LICENSE). You may use, modify and redistribute the project's original instructions, code and documentation, including commercially, while retaining the copyright and permission notice. The license provides no warranty. Referenced third-party standards and source material retain their own rights; see [license and attribution](LICENSE_STATUS.md).

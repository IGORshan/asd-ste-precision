# Portability

Review date: 2026-11-29. Target documentation establishes installation conventions; it does not establish that this export was run in those applications.

## Capabilities

| Capability | Requirement | Export handling |
| --- | --- | --- |
| Rewrite, summarize, translate, source-based answer | An instruction-following language model with the supplied material and rules | Preserve the original rules and source-boundary checks |
| Load rules and examples | Read local/attached UTF-8 Markdown, or include those files in context | Preserve a self-contained relative directory tree |
| Explicit invocation | Host-specific discovery and invocation controls | Codex metadata disables implicit invocation; Claude installer adds its equivalent metadata; other hosts require explicit requests |
| Optional fact verification | Authorized browsing/retrieval tools when the task needs external facts | Keep host-specific permission rules; no browser dependency for a normal supplied-text rewrite; do not claim verification if unavailable |
| Install helper | Python 3.9+, filesystem write access to the chosen project | Standard library only; no network calls, credentials or package installation |
| OpenAI display metadata | Host supports agents/openai.yaml | Optional metadata, not a universal requirement |
| UI icon | Host supports the supplied static SVG | Preserve source artwork; no remote images, scripts or event handlers |

No proprietary tool namespace, private file ID, runtime download, service token or ChatGPT account binding is required by the core rewriting workflow. Historical evidence references earlier host environments; those paths and private storage IDs have been anonymized. External articles and standards links are attribution/context, not executable runtime dependencies.

## Target evidence

| Target | Status | Evidence | Unverified |
| --- | --- | --- | --- |
| Agent Skills directory format | Structurally reviewed | Safe YAML parsing, name/directory agreement, complete local references, file inventory | No official certification claimed |
| Codex local skills | Structurally reviewed | Current docs reviewed; installer copy and explicit-only metadata checked in a clean temporary project | Codex discovery and actual model execution; CLI unavailable in this environment |
| Claude Code local skills | Structurally reviewed | Current docs reviewed; generated frontmatter parsed; body/resource equality and project copy tested | Claude discovery, actual model execution and host enforcement; CLI unavailable |
| Generic file-capable agent | Structurally reviewed | One relative entry and complete rules are provided | Automatic integration and model-specific adherence |
| Plain chat/model API | Manual application only | Rules can be supplied as context | Automatic resource loading, context limits, tools and platform-specific semantics |

No target row is labelled runtime-tested by this export. The package-level `ready` status concerns reviewed source completeness and delivery; it does not change these target rows.

## Adaptations

1. Promote the original `source/` tree to the canonical `skills/ste-precision/` directory, eliminating a redundant account-plugin forwarding entry.
2. Add `/ste-precision` and an explicit request to apply the bundled instructions as recognized invocation forms. Keep S/L resolution, source scope, writing rules and explicit-only intent unchanged.
3. Remove legacy `policy.products` values from optional OpenAI metadata. Retain `allow_implicit_invocation: false`, title, description, default prompt and icon. Host-specific product identifiers are not portable compatibility declarations.
4. Generate Claude's `disable-model-invocation: true` only at installation. No behavior forks or extra tools are introduced.

## Official documentation reviewed

- [Agent Skills specification](https://agentskills.io/specification): directory/frontmatter structure.
- [OpenAI local skills](https://learn.chatgpt.com/docs/build-skills): project `.agents/skills/` and optional explicit-only OpenAI metadata. The older developer URL redirected here during review.
- [Claude Code skills](https://code.claude.com/docs/en/skills): project `.claude/skills/`, `/name` invocation, and explicit-only metadata.

Recheck these documents if target discovery rules change. The project installer targets local execution; it makes no account-sync or cloud-session installation claim.

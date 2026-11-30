# Platform compatibility

ASD-STE Precision needs an assistant that can read and follow the bundled Markdown instructions. A normal rewrite uses the material you supply; it does not require a browser, API key, or separate service.

## Where and how to use it

| Host | Setup | Invocation |
| --- | --- | --- |
| Codex | Install into the project's `.agents/skills/ste-precision/` directory. | Explicitly invoke `$ste-precision S` or `$ste-precision L`. |
| Claude Code | Install into the project's `.claude/skills/ste-precision/` directory. | Explicitly invoke `/ste-precision S` or `/ste-precision L`. |
| Other file-capable assistants | Provide the complete `skills/ste-precision/` directory. | Ask the assistant to apply `SKILL.md` and its referenced rules. |
| Plain chat or a model API | Supply the instructions and applicable reference files in context. | Explicitly request the skill; automatic file loading depends on the host. |

See the [README](../README.md#get-started) for installation commands. The installer uses Python 3.9+ and the standard library. It prepares local project files and does not synchronize them to an account or cloud session.

Loading only `SKILL.md` is insufficient: the assistant also needs the shared rules and selected S/L profile. Codex metadata disables implicit invocation; the Claude installer adds the equivalent setting.

## What has been checked

Automated tests check file copying, required resources, installation metadata, and protection of existing installations. Actual discovery, invocation, and model behavior in Codex and Claude Code remain unverified for this package. Other hosts also need their own checks; accepting Markdown does not guarantee adherence to the rules.

See [Validation](VALIDATION.md) for the checks and their scope.

## Host documentation

- [Agent Skills specification](https://agentskills.io/specification)
- [OpenAI local skills](https://learn.chatgpt.com/docs/build-skills)
- [Claude Code skills](https://code.claude.com/docs/en/skills)

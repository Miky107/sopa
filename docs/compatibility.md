# Compatibility, installation, and hooks

Documentation checked on 3 November 2026. See [harness review](harness-review.md) and [research.md](research.md) for
official sources. Capabilities must be checked in the installed client.

## Shared core

The two `SKILL.md` entries use common name/description frontmatter and Markdown
instructions. `sopa-review` links to resources in the sibling `sopa` folder:
install **both folders together**. The root portable manifest is canonical
identity metadata; the two host manifests provide compatibility. There is no
server, credential, telemetry, or external dependency declared by this package.

| Capability | Claude Code | Codex |
| --- | --- | --- |
| Marketplace catalog | `.claude-plugin/marketplace.json` on the default branch | `.agents/plugins/marketplace.json` on the `marketplace` branch |
| Shared instructions | `skills/` | `skills/` through plugin or skill installation |
| Host manifest | `.claude-plugin/plugin.json` | Root `plugin.json`, compatibility `.codex-plugin/plugin.json` |
| Native specialists | Root `agents/*.md` | Optional standalone TOML templates under `adapters/codex/agents/` |
| Web and documents | Host tools and permissions | Host tools and permissions |
| Without delegation | Separate sequential passes | Separate sequential passes |
| Hooks in this version | None registered | None registered |

Both catalogs resolve to the generated `marketplace` branch, which CI rebuilds
for each released version. Installing `sopa@sopa` brings both skills and their
references together. No Python, local build or MCP server is needed to use the
installed workflows. Oh My Pi reads the Claude catalog; agents that only read
the Agent Skills layout install the two skill folders from the same branch.
See [marketplace setup](marketplaces.md).

Standalone archives contain their own copies of the shared reference library;
see [ChatGPT web](chatgpt-web.md) for host-dependent import support. Archive
validation does not establish web installation. They do not require sibling
skill installation, but source-folder installations still require both folders.
The generated skills-only plugin excludes native agents, hooks, and developer docs.

The root Claude agents are not automatically imported as Codex custom agents.
If desired, copy the Codex templates to a supported personal `~/.codex/agents/`
or project `.codex/agents/` location after inspecting existing names. This is an
optional manual setup step; sopa never overwrites settings or agents. For every
drafted or revised text (the handoff scales with its length), the skill explicitly requests
two bounded reviewers when the host permits delegation. A generic agent can
perform either handoff without registering custom roles. Higher-priority host
rules and a user opt-out still apply. The coordinator provides the installed
reference path/content in each handoff and waits for actual results.

Claude wrappers restrict tools to reading and, for requirements, web access.
Codex templates inherit the parent's permissions; their no-write instructions
are behavioral guidance, not an enforced permission sandbox. Neither adapter
grants access the host did not already have.

## Degradation

- No web access: provisional requirements and a precise pending verification list.
- No local file access: use attachments or pasted excerpts; do not claim a folder audit.
- No subagents: self-review passes, never presented as independent and not labelled on the deliverable; required
  independence stays pending.
- No renderer: editable text with layout checks pending, not a verified final PDF.
- No persistent storage: work in conversation and return a compact case handoff.
- No memory source: use supplied materials; do not infer a biography.

The core must not silently fail when optional tools are absent.

Read references separately and recover truncated ranges. Optional stdlib Python
helpers provide bounded reference chunks and a declared handoff/hash check; they
are bundled with standalone uploads too. Neither is a hook or mandatory runtime
dependency. The handoff checker detects stale/incomplete declarations; it cannot
authenticate agent identity, judge prose, verify facts or inspect a renderer.

## Optional hook design, not registered configuration

| Candidate event | Intended behavior | Limit |
| --- | --- | --- |
| Session start | Discover an explicit active case pointer within the current workspace | No personal-history injection, global scan, or automatic dossier creation |
| After a relevant successful write | Mark reviews/exports for the changed document stale | Restricted to registered case documents; no rewrite or new LLM call |
| Explicit final-check operation | Count/check limits and validate declared references; request a render if available | Deterministic results separated from editorial judgment |
| Session end | Offer a compact handoff when needed | No forced rewrite, hidden memory update, or blocking score loop |

Before shipping any hook: define its exact host event and input schema, quote
paths safely, scope reads and writes to the case, skip unrelated files, avoid
network access and private-text logs, bound execution, and document failure
behavior. Unknown/malformed events must not authorize broader work. A hook cannot
guarantee interception of every external editor, shell write, or remote action.

Use `${PLUGIN_ROOT}` on the Codex side and the documented host variable on the
Claude side when implementing adapters. Do not hardcode a developer's home path.
Recheck supported events and trust handling before implementing an adapter.
Codex bundled hooks require user trust, and public directory submission currently
has restrictions on hook packages. A skills-only distribution remains the baseline.

## Release checks

1. Run local package checks and the relevant host validator.
2. Load in a fresh session from a writing folder outside this checkout.
3. Confirm both skills discover their shared references.
4. Try each native specialist with a bounded brief; inspect actual tools and output.
5. Run [editorial scenarios](../evals/scenarios.md), including missing-capability cases.
6. Check current publication rules and prepare a host-specific archive if needed.

The repository marketplace does not imply publication in a universal public
directory, hook trust, or live editorial evaluation. Native installer checks are
recorded in [validation](validation.md).

For Claude evaluations, separate plugin discovery, parsed invocation, exposed
instructions, completed reference reads, and actual behavior. A direct command
can load a skill without a model-originated `Skill` call. The
[native observability protocol](../evals/native-observability.md) and its offline
trace auditor record what the client actually exposed without treating a
successful process or an attractive response as proof of every step.

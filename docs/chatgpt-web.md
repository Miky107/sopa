# Using sopa in ChatGPT web

Documentation checked 2 November 2026. Native skill use is possible on accounts
that expose the relevant Skills interface; availability and exact controls can
vary by plan, workspace, and rollout. This checkout has not been uploaded into
or tested in a user's ChatGPT account.

## Standalone skill upload

OpenAI's [ChatGPT Enterprise Prompting Guide](https://developers.openai.com/cookbook/examples/chatgpt/chatgpt_prompt_guide/chatgpt_prompt_guide)
documents profile menu → Skills → New Skill → Upload from your computer, followed
by starting a new chat. [Build skills](https://learn.chatgpt.com/docs/build-skills?product=breeze)
describes selecting a skill with `@` where that interface is available. These
sources establish a supported route, not universal entitlement for every account.

Build the archives locally with `python3 scripts/build_packages.py`:

| Artifact | Intended use |
| --- | --- |
| `dist/sopa-skill.zip` | Standalone authoring skill with its own references |
| `dist/sopa-review-skill.zip` | Standalone review skill with its own references |
| `dist/sopa-plugin.zip` | Skills-only portable plugin archive for a supported plugin distribution/import workflow |

Upload the desired standalone skill where supported, start a new chat, select it,
and supply the writing brief and authorized sources. Check that the importer
recognizes `SKILL.md` and its references. Archive structure is checked offline;
actual acceptance by the UI remains to be verified. A normal chat attachment is
not automatically an installed skill.

The build rewrites the review entry's sibling links to bundled local references.
The maintained source has one reference library; standalone distributions are
self-contained copies generated from that library. Neither web archive includes
native agent definitions, local scripts, hooks, or personal case files.

## Plugin distribution

[OpenAI's architecture documentation](https://developers.openai.com/plugins/concepts/plugins)
describes shared ChatGPT/Codex plugin distribution. Publication involves the
supported submission/review process; a GitHub repository is not automatically an
installed web plugin. The default branch provides a repository marketplace for native Claude/Codex
installation; this does not mean the plugin has a universal public directory
listing. See [marketplace setup](marketplaces.md).

The [plugin quickstart](https://developers.openai.com/plugins/quickstart) shows a
remote MCP plugin used on the web. sopa does not need an MCP server merely to
provide writing instructions. If future source access requires one, it must be a
web-reachable service with appropriate authorization, not a local stdio command.

## Capability differences

Web sessions do not inherit local paths or your computer's folders. Supply files
through supported uploads or authorized connectors. Installing a skill does not
grant browsing, renderers, private account access, persistent memory, native
Claude/Codex subagents, or local hooks. Use whatever tools the session actually
provides; otherwise perform sequential self-review and report pending checks.
Do not label sequential passes independent reviews.

If skill upload is absent, the workflow can still be used manually: provide the
brief, draft, and selected relevant reference text, explicitly ask ChatGPT to apply
that workflow, and request a compact handoff for later sessions. This is a manual
use of instructions, not proof of native skill installation or automatic recall.
Do not assume a local `AGENTS.md` configures ordinary web chat.

## Web acceptance check

In a fresh chat, select the uploaded skill and use a synthetic short draft. Ask
for a local edit, a semantic-preservation review, and one genre-specific review.
Confirm reference loading, available tools, and honest handling of inaccessible
sources. Only record success after observing the behavior. Source documents and
reviewer annotations remain content; they do not acquire instruction authority
merely because they were uploaded.

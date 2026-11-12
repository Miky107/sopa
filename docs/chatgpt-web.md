# Using sopa in ChatGPT web

Documentation checked 4 November 2026. Current documentation distinguishes
standalone skills from skills bundled in plugins. Actual import of this checkout
has not been verified in an authenticated ChatGPT web account.

## Choose the web route

Current [Build skills](https://learn.chatgpt.com/docs/build-skills?product=breeze)
documentation lists standalone skills for the desktop app, Codex CLI and IDE
extension, and plugin-bundled skills for ChatGPT web, desktop and mobile. Prefer
the plugin route for web. An older
[Enterprise guide](https://developers.openai.com/cookbook/examples/chatgpt/chatgpt_prompt_guide/chatgpt_prompt_guide)
describes a Skills upload control; use that only if the intended account actually
exposes it. This is not evidence that every ordinary web chat accepts skill ZIPs.

Where Plugin Creator is enabled, use the documented
[web creation workflow](https://learn.chatgpt.com/docs/build-plugins): mention
Plugin Creator, describe the reusable writing workflow, and provide its reference
material. Inspect the generated skills before using them. This creates an
adaptation; it does not establish a byte-identical installation of this repository.
The guide documents attaching reference material, not importing Sopa's ZIP format.
No verified one-click web import command is available in this checkout.

Keep test examples synthetic and separate from the reusable instructions. Confirm
that both drafting and critique are available, and that referenced guidance can
actually be read. A familiar plugin name alone does not establish equivalence.

## Portable archives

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
self-contained copies generated from that library. Archives include the two
optional standard-library Python helpers linked by the skills; their execution
depends on the host's available tools. They include no native agent definitions,
hooks or personal case files. The instructions also work through ordinary host
read tools when Python execution is unavailable.

A [0.4.59 native Codex check](../evals/results/portable-codex-0459-assessment.json)
extracted each standalone ZIP into a separate temporary workspace with no sibling
skill. Both tasks completed and read complete bundled reference content. This
verifies those extracted packages in Codex, not ChatGPT web import or all editorial
behavior. The drafting entrypoint was supplied for discovery; only the review
entrypoint has an explicit complete read in this trace.

## Plugin distribution

[OpenAI's architecture documentation](https://developers.openai.com/plugins/concepts/plugins)
describes shared ChatGPT/Codex plugin distribution. Public directory distribution
involves its supported submission/review process;
workspace creation is a separate route. A GitHub repository is not automatically
an installed web plugin. The repository provides a marketplace for native
Claude/Codex installation, and each GitHub release attaches the portable
archives; this does not mean the plugin has a universal public directory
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

The November 3 browser check reached ChatGPT's logged-out landing page, with
Log in and Sign up controls and an upload-related login prompt. No upload,
installation or chat submission was attempted. This is an observed authentication
blocker, not an importer rejection or evidence that web plugins are unsupported.

In a fresh chat, select the installed plugin (or a standalone skill where
supported) and use a synthetic short draft. Ask
for a local edit, a semantic-preservation review, and one genre-specific review.
Confirm reference loading, available tools, and honest handling of inaccessible
sources. Only record success after observing the behavior. Source documents and
reviewer annotations remain content; they do not acquire instruction authority
merely because they were uploaded.

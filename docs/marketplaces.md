# Marketplace installation

Sopa ships two catalogs on the default branch:

| Client | Catalog | Source of the installed plugin |
| --- | --- | --- |
| Claude Code | `.claude-plugin/marketplace.json` | `./` |
| Codex | `.agents/plugins/marketplace.json` | Local source `./` within the cloned repository |

Both expose the install identifier `sopa@sopa`. The plugin is the repository
root, with portable, Claude, and Codex manifests, two skills, all shared references,
and the soup icon. Claude also discovers the root native agent definitions.
Codex's optional TOML agent templates remain an advanced, separate setup;
the writing workflows work without installing them.

## Install from GitHub

Claude Code:

```sh
claude plugin marketplace add Miky107/sopa
claude plugin install sopa@sopa
```

Codex:

```sh
codex plugin marketplace add Miky107/sopa
codex plugin add sopa@sopa
```

Start a new chat/session after installation and invoke the corresponding skill.
Current clients with a marketplace UI can add the same repository and select Sopa.
Availability of those controls depends on the client.

The repository is private at this snapshot: read access is required. If using
SSH credentials, use `git@github.com:Miky107/sopa.git` as the marketplace source
instead of `Miky107/sopa`. The two forms resolve the same repository. Do not put
access tokens in catalogs or installation commands committed to the repository.

No separate `--ref marketplace` is required. Unlike a plugin with a compiled
server, Sopa can be installed directly from its source files. Python is only for
development checks, optional archive generation and optional local review helpers;
the skills can use ordinary host reads without Python.
Browsing and document capabilities come from the host; no extra service is bundled.

## Local development

Both clients accept the checkout directory as a marketplace source:

```sh
claude plugin marketplace add /absolute/path/to/sopa
claude plugin install sopa@sopa
```

```sh
codex plugin marketplace add /absolute/path/to/sopa
codex plugin add sopa@sopa
```

Use a separate temporary marketplace name for smoke tests so the test does not
replace an existing installed source. Inspect both skills, shared references, and
icon under the installed path. Codex and Claude native installers were exercised
with such a temporary source; see [validation](validation.md).

Installing from the checkout and installing from a Git source use the same root
plugin layout. Git source access is a separate check; do not equate a local smoke
test with verification of every user's authentication or client version.

## Updates and maintenance

The registered Git source tracks its default branch. Maintain both catalogs in
the same commit as incompatible layout changes. Bump the version in all three
plugin manifests when changing runtime content: skills, helpers, agents, icons
or manifest behavior. Do not publish different runtime content under an
already-distributed version. Documentation and evaluation-only commits may follow
a release without changing its runtime version; compare runtime bytes separately
from the full checkout when verifying such an installation.

Refresh a configured source with `claude plugin marketplace update sopa` or
`codex plugin marketplace upgrade sopa`. Use the client's plugin update/reinstall
flow afterward and start a new session. A fixed Git revision deliberately does
not track future updates.

The [CI workflow](../.github/workflows/ci.yml) validates both catalogs, shared
resources, installation boundaries, and reproducible upload archives. It never
creates Git identities or writes a generated publication branch. To make changes
available from GitHub, publish the validated commits to the default branch.

Repository marketplace distribution is separate from submission to a vendor's
public directory. Such a submission has its own license, artwork, review, and
policy requirements. Do not block repository installation on directory-only rules.

## Official references

- [Codex developer commands](https://learn.chatgpt.com/docs/developer-commands)
- [OpenAI plugin packaging and marketplace schema](https://developers.openai.com/plugins/build/plugins)
- [Claude marketplace creation and source paths](https://code.claude.com/docs/en/plugin-marketplaces)

Commands and native installation were checked with Codex CLI
`0.166.0-alpha.5.1` and Claude Code `2.1.316`.

The [0.4.44 local-marketplace check](../evals/results/claude-marketplace-0444.json.gz)
also exercises Claude Code `2.1.317`: two skills and three agents are discovered,
the installed bundle matches the staged source, and a normal session loads Sopa
without `--plugin-dir`. Temporary installs and catalog entries were removed.
This is local-source evidence; GitHub read access is a separate requirement.
The native inventory reports zero hooks and zero MCP servers. Sopa's helpers
are invoked explicitly by the workflow; they are not installed lifecycle gates.

For unattended verification, distinguish installation from session configuration.
As the [CLI reference](https://code.claude.com/docs/en/cli-reference) specifies,
`--restricted` ignores user, project and local settings. It therefore does not
test automatic loading of a locally enabled plugin. A `--plugin-dir` evaluation
tests session loading instead. Normal local-settings startup was tested with
only Read/Skill tools and an empty exclusive MCP configuration. Denied reference
reads were retained; a later run explicitly included the staged plugin directory
in its working directories and read the reference successfully. No global tool
permissions were changed. The model still exceeded its requested word cap, which
is an editorial failure rather than an installation failure.

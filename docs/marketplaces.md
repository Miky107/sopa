# Marketplace installation

Sopa is developed on the default branch and installed from a generated
`marketplace` branch. That branch holds only what a client runs: the three
plugin manifests, both skills with their references and helpers, the native
agent definitions, the icon, and two catalogs.

| Client | Catalog read | Source of the installed plugin |
| --- | --- | --- |
| Claude Code | `.claude-plugin/marketplace.json` on the default branch | GitHub source at ref `marketplace` |
| Oh My Pi | The same catalog | The same source |
| Codex | `.agents/plugins/marketplace.json` on the `marketplace` branch | Local source `./` within that branch |

All expose the install identifier `sopa@sopa`. The Codex catalog exists only in
the generated branch. Claude also discovers the native agent definitions.
Codex's optional TOML agent templates remain an advanced, separate setup; the
writing workflows work without installing them.

## Install from GitHub

Claude Code:

```sh
claude plugin marketplace add Miky107/sopa
claude plugin install sopa@sopa
```

Codex:

```sh
codex plugin marketplace add Miky107/sopa --ref marketplace
codex plugin add sopa@sopa
```

Oh My Pi:

```sh
omp plugin marketplace add Miky107/sopa
omp plugin install sopa@sopa
```

Agents without a plugin marketplace that read the Agent Skills layout, through
the [`skills` CLI](https://github.com/vercel-labs/skills):

```sh
npx skills add https://github.com/Miky107/sopa/tree/marketplace --skill sopa sopa-review
```

Install both skills together: `sopa-review` reads the references in the sibling
`sopa` folder. This route installs skills only, without the specialist agents.

Start a new chat/session after installation and invoke the corresponding skill.
Clients with a marketplace UI can add the same repository and select Sopa.
Availability of those controls depends on the client.

The repository is private at this snapshot: read access is required. If using
SSH credentials, use `git@github.com:Miky107/sopa.git` as the marketplace source
instead of `Miky107/sopa`. The two forms resolve the same repository. Do not put
access tokens in catalogs or installation commands committed to the repository.

Oh My Pi clones the plugin source over HTTPS even when the marketplace was
added over SSH, so while the repository is private it needs HTTPS credentials
for GitHub in Git (for example a credential helper). Installation failed on a
machine with SSH access only.

A Codex marketplace registered before 0.4.65 without `--ref marketplace` reads
the default branch, which no longer carries a Codex catalog. Remove it and add
it again with the command above.

Python is only for development checks, archive generation and optional local
review helpers; the skills can use ordinary host reads without Python.
Browsing and document capabilities come from the host; no extra service is bundled.

## Release process

A release is a manifest version that has no tag yet.

1. Change the runtime files and set the new version in `plugin.json`,
   `.claude-plugin/plugin.json`, `.codex-plugin/plugin.json` and the plugin
   entry of `.claude-plugin/marketplace.json`. The validator rejects a mismatch.
2. Push to the default branch.
3. The [release workflow](../.github/workflows/release.yml) runs
   `scripts/check_release.py`. For an untagged version it validates, tests,
   builds the archives and the release tree, replaces the `marketplace` branch
   with that tree, then creates the tag `v<version>` and a GitHub release with
   the three archives attached.

Commits that leave the version unchanged publish nothing. Documentation and
evaluation commits may follow a release freely. A change to runtime files
(`skills`, `agents`, `adapters`, `assets` or a plugin manifest) under an
already tagged version fails the [validation workflow](../.github/workflows/ci.yml):
a released version must not change.

The `marketplace` branch is rewritten as a single commit on each release and is
never edited by hand. The release commit on that branch is authored by the
workflow's bot identity inside CI; no local Git identity is involved.

## Local development

The catalog on the default branch points at the released branch, so adding the
checkout as a marketplace installs the release, not your working tree. To try
uncommitted changes, either load the checkout for one session:

```sh
claude --plugin-dir /absolute/path/to/sopa
```

or build the release tree and add it as a local marketplace:

```sh
python3 scripts/build_packages.py
claude plugin marketplace add /absolute/path/to/sopa/dist/marketplace
omp plugin marketplace add /absolute/path/to/sopa/dist/marketplace
codex plugin marketplace add /absolute/path/to/sopa/dist/marketplace
```

A local marketplace is also named `sopa`, so it replaces a registered GitHub
source of the same name. Remove it and add the GitHub source again afterwards.
A local smoke test does not verify every user's authentication or client version.

## Updates and maintenance

The registered source tracks the `marketplace` branch, which changes only when
a new version is released. An installation therefore matches the tree of its
version's tag for the runtime paths, not the tip of the default branch.

Refresh the catalog, update the installed plugin, then start a new session.
Refreshing the catalog alone is not evidence that a chat loaded the new runtime.
For a Git-backed marketplace, use the sequence for your client:

Claude Code:

```sh
claude plugin marketplace update sopa
claude plugin update sopa@sopa
claude plugin list --json
```

Run from the writing folder so project/local installation scope is available.
If the same plugin is installed at several scopes, select the intended one with
`claude plugin update sopa@sopa --scope project` (or `user` or `local`). Inspect
the listed installation and version rather than assuming all scopes changed.

Codex:

```sh
codex plugin marketplace upgrade sopa
codex plugin add sopa@sopa --json
codex plugin list --marketplace sopa --json
```

Oh My Pi:

```sh
omp plugin marketplace update sopa
omp plugin upgrade sopa@sopa
omp plugin list
```

For Codex, check the `sopa@sopa` entry in `installed`, its `version`, and `enabled: true`.
The install result also supplies `installedPath`. Compare its manifest version
with the intended release's manifest, not the version of the Codex executable.
Sopa's recorded Codex upgrades use this refresh-then-add sequence; the commands
are documented in the [official reference](https://learn.chatgpt.com/docs/developer-commands).
Claude's update and scope behavior is documented in its
[plugin commands reference](https://code.claude.com/docs/en/plugins/cli-reference).

A fixed Git revision deliberately does not track future updates. A local-source
marketplace reads its checkout; update that checkout rather than expecting a Git
marketplace refresh to fetch it. Do not delete caches or remove an installation
as the first response to a version mismatch.

### Check the session, not only the installation

Start a new chat/session and explicitly invoke the writing or review skill. When
diagnosing an unexpected result, inspect the actual skill read in that run and
its installed manifest. A current installation does not establish which version
an earlier or resumed conversation used. Preserve the old trajectory when
comparing behavior; do not relabel it with today's installed version.

If the skill is missing, first check the selected marketplace, installation
scope, enabled state and client support. If the expected version loads but the
writing is weak, inspect the draft and actual reviewer calls; reinstalling is
not evidence of an editorial fix. See [the completion audit](design-completion-audit.md)
for the distinction between runtime exposure and writing outcomes.

The [validation workflow](../.github/workflows/ci.yml) checks the catalog, the
generated release tree, shared resources, installation boundaries, version
drift and reproducible upload archives on every push. Publication is the
[release process](#release-process) above.

Repository marketplace distribution is separate from submission to a vendor's
public directory. Such a submission has its own license, artwork, review, and
policy requirements. Do not block repository installation on directory-only rules.

## Official references

- [Codex developer commands](https://learn.chatgpt.com/docs/developer-commands)
- [OpenAI plugin packaging and marketplace schema](https://developers.openai.com/plugins/build/plugins)
- [Claude marketplace creation and source paths](https://code.claude.com/docs/en/plugin-marketplaces)

- [Oh My Pi](https://github.com/can1357/oh-my-pi)
- [Cursor plugin reference](https://cursor.com/docs/reference/plugins)

Commands and native installation from the default branch were checked with
Codex CLI `0.166.0-alpha.5.1` and Claude Code `2.1.316`. The release-branch
checks for 0.4.65 are in [validation](validation.md).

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

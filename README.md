<div align="center">

<img src="assets/sopa.svg" width="112" alt="Sopa, a steaming bowl of soup" />

# Sopa

**A writing companion for clear arguments, grounded claims, and your own voice.**

_Read closely. Connect the evidence. Make every revision count._

[Getting started](#getting-started) · [How it works](#how-it-works) · [Writing workflows](#writing-workflows) · [Development](#development)

</div>

---

Good writing gives readers a reason to keep reading and the evidence to understand your point. **Sopa helps you build that connection.**

Bring a draft, a question, reviewer comments, or a folder of source material. Sopa helps you clarify the purpose, develop the argument, check the claims, and revise while preserving what you mean.

Use it for any text: emails, messages, posts, letters, CVs, speeches, papers, essays, applications, proposals, reports, and narrative projects. The criteria follow the genre and audience: a research paper needs supported conclusions; a personal statement needs a convincing connection between experience and direction; a story needs a voice and choices that matter.

## See it in practice

| Your request | What Sopa examines |
| :--- | :--- |
| “Make this paragraph stronger.” | Its purpose, supporting material, and connection to the argument. |
| “Address these reviewer comments.” | What each concern needs and whether the revision actually resolves it. |
| “Reply to this email” or “draft a short note.” | The action requested, one ask, the recipient's next step, and only specifics you supplied. |
| “Prepare my application.” | Current requirements, relevant experience, and the case for this opportunity. |
| “Review this manuscript.” | Contribution, citations, methods, results, and the scope of its conclusions. |
| “Does this still sound like me?” | Voice, meaning, and changes to your position or certainty. |
| “It's correct, but I don't want to keep reading.” | The line of thought, unnecessary reading effort, rhythm, and what gives this audience a reason to continue. |

> **Your ideas and judgments remain yours. Every edit should help you express them.**

## How it works

<div align="center">

**Intention · Reader context · Material · Interpretation · Revision**

</div>

Establish what the author intends, what the reader already knows, what material
is available and what the text should let the reader understand. Then select
the operations needed: choosing material, grounding claims, organizing ideas,
drafting, comparing versions and evaluating the result. A small correction needs
no full workflow or saved brief. Genre guides supply conventions when useful;
they do not determine the intervention.

Review includes implications as well as explicit claims: an intention must not
become a promise, a question must not become agreement, and a smoother revision
must not lose the author's point. A reader receives the shared context their
real counterpart would have, including the relevant preceding exchange.

A small edit stays small. Research and document tools are used when the task and host support them; review before delivery is always performed.

### Local editorial tools

The optional Python CLI works immediately with Python 3.11+, without additional
packages, accounts, network access or paid services:

```sh
python3 <installed-skill>/scripts/editorial.py compare --input request.json
```

Use `compare` for located revision differences and protected fragments, `anchors`
for exact source quotes, `coverage` for declared matters and their passages,
`constraints` for explicit limits and required text, and `leads` to locate
chatbot residue, stray Markdown and the stock phrasing listed by Wikipedia's
AI Cleanup project. JSON can also come from stdin.
The tools never rewrite a draft or assign a quality score. Their mechanical
observations stay separate from the agent's semantic judgments: a matching quote
does not establish support or relevance. Ordinary writing needs no tool call
unless there is a useful check to perform. See the
[contracts and examples](skills/sopa/references/editorial-tools.md).

Every text Sopa drafts or revises, from a one-line message to a full application,
is reviewed before delivery: two bounded model reviewers when delegation is
available (one for evidence, one for the reader's first encounter), otherwise
separate self-review passes, with required independence left pending. The handoff
scales with the text; the review does not. The review is not announced on the
deliverable: no badge or scope label, unless the author asks how it was reviewed
or a required review is still pending.

Reading ease matters alongside correctness. A grammatical revision can still
feel stiff or bury the point. Preserve a voice that works, explain what this
reader needs, and leave effective wording alone. Use a
[short reader session](evals/reader-session.md) when actual feedback would help.

## Writing workflows

Sopa provides two entry points:

- **`sopa`** — develop, research, draft, or edit substantive writing.
- **`sopa-review`** — critique an existing draft with prioritized, actionable findings.

### Try asking

> Use Sopa to turn these analyses into a manuscript outline. Separate what the results show from what we can only hypothesize.

Or:

> Use Sopa Review to examine this marked draft. Explain the reader problem behind each comment before suggesting changes.

You can also ask for application research, a revision of an essay, or feedback on narrative continuity. Sopa adjusts its review to the document and the sources you provide.

CV work includes academic and role-focused formats, plus individual or team
narrative CVs. Use the actual call's structure and connect selected contributions
to the capability it asks you to demonstrate.

## Getting started

Every route installs the same released files: both skills, their shared
references and the specialist agents. Releases are built by CI on the
`marketplace` branch; the default branch is the development source.

### Claude Code

```sh
claude plugin marketplace add Miky107/sopa
claude plugin install sopa@sopa
```

Start a new session in your writing folder. Invoke `/sopa:sopa` or
`/sopa:sopa-review`. Claude's three specialist agents are used for the mandatory
review when delegation is permitted.

### Codex

```sh
codex plugin marketplace add Miky107/sopa --ref marketplace
codex plugin add sopa@sopa
```

Start a new chat and invoke `$sopa` or `$sopa-review`.

### Oh My Pi

```sh
omp plugin marketplace add Miky107/sopa
omp plugin install sopa@sopa
```

### Cursor and other agents

Agents that read the Agent Skills layout can install the two skills with the
[`skills` CLI](https://github.com/vercel-labs/skills). Install both: the review
skill reads the references of the writing skill.

```sh
npx skills add https://github.com/Miky107/sopa/tree/marketplace --skill sopa sopa-review
```

Add `-a cursor`, `-a opencode` or another agent name to choose the target, and
`-g` to install for every project. Cursor can also load the released tree as a
local plugin from `~/.cursor/plugins/local/sopa`; that route has not been
tested with a Cursor installation.

### Access and updates

Sopa uses your client's existing tools and needs no additional service, API key,
Python runtime, or server to run its writing workflows.

This repository is currently private, so installers need read access. If your
GitHub access uses SSH, use `git@github.com:Miky107/sopa.git` in place of
`Miky107/sopa` in the first command for your client.

See [marketplace setup](docs/marketplaces.md) for the release process, local
development and [update and version checks](docs/marketplaces.md#updates-and-maintenance).
After updating, start a new chat; an earlier conversation may have loaded an
older version.

### ChatGPT web

Use a skills-based plugin in a workspace that supports plugin creation or
installation. OpenAI documents plugin-bundled skills for the web; standalone
skill ZIP upload is not a universal web installation route.

Sopa's GitHub marketplace installs into the native clients above. It does not
publish Sopa to ChatGPT's plugin directory or automatically install it on the web.
Each [GitHub release](https://github.com/Miky107/sopa/releases) carries the
portable archives. See [ChatGPT web setup](docs/chatgpt-web.md) for the
documented Plugin Creator route and a manual fallback. Import and execution of this
checkout in an authenticated web account remain unverified.

The host supplies browsing, file access, and document tools. Sopa identifies
checks it cannot perform when those tools are unavailable.

## What's inside

| Component | Purpose |
| :--- | :--- |
| **Writing skills** | Coordinate drafting and critique at the requested depth. |
| **Genre profiles** | Apply criteria for scholarly, personal, professional, and creative work. |
| **Evidence and feedback protocols** | Track support, interpret comments, and verify the effect of revisions. |
| **Reviewers** | Examine requirements, factual support, or reader comprehension in a focused context. |
| **Research and examples** | Document findings, source limitations, and public text–feedback–revision comparisons. |
| **Portable packages** | Build self-contained skills and a skills-only plugin archive. |

Your documents, annotations, and private case memory stay in your own workspace. This repository contains reusable instructions and public-source analysis. No credentials, hosted document store, MCP server, or automatic submission service are required by the package.

## Development

Python 3.11 or later is needed for the package tools:

```sh
python3 scripts/validate_package.py
python3 scripts/check_release.py
python3 -m unittest discover -s tests -v
python3 scripts/build_packages.py
```

To release, change the version in the three plugin manifests and the catalog,
then push to the default branch. CI publishes the `marketplace` branch, the tag
and the archives; see [marketplace setup](docs/marketplaces.md#release-process).

If Claude Code is installed, validate its plugin manifest with `claude plugin validate .`.

Source landmarks:

- [`skills`](skills) — writing workflows and shared references.
- [`.claude-plugin`](.claude-plugin) — Claude manifest and the catalog that points clients at the `marketplace` branch.
- [`.github/workflows`](.github/workflows) — validation and the release that builds that branch.
- [`agents`](agents) — optional Claude Code specialists.
- [`adapters/codex`](adapters/codex) — optional Codex agent templates.
- [`scripts`](scripts) — offline validation and reproducible distribution builds.
- [`evals`](evals) — synthetic scenarios, the with/without comparison harness, and recorded results.
- [`docs`](docs) — architecture, research, compatibility, and validation records.

The [current design audit](docs/design-completion-audit.md#current-evidence-and-open-decisions)
separates installed-runtime observations, open editorial problems and unverified
host capabilities. It does not treat a passing example as general reliability.

The historical [consolidation review](docs/consolidation-review-2026-11-03.md) records native
marketplace installation in both clients, bounded Claude/Codex comparisons, and
a real three-turn document workflow. It also records remaining semantic failures,
export limitations and evaluation gaps. Human-reader assessment and authenticated
ChatGPT web import remain pending. The
[with/without comparison](docs/baseline-comparison-2026-11-03.md) retains historical
results, errors, ties and order disagreements; these do not guarantee factual
fidelity or cap compliance. See the [validation record](docs/validation.md) for
exact tested versions and checks.

A [peer-skill review](docs/peer-writing-skills-review.md) compares public writing
workflows from Anthropic, OpenAI and community projects, with bounded adaptations
and retained native-probe failures.

A [source-folder export exercise](docs/export-workspace-behavior-2026-11-03.md)
adds checked DOCX/PDF artifacts, an incomplete native delivery, and separately
recorded coordinator completion.

For research degrees, Sopa distinguishes cohort admission, advertised doctoral
positions, and applicant-designed proposals. It reviews research judgment,
future direction, verified fit, supervisor enquiries, and complementary packet
roles using guidance whose authority and scope remain explicit.

Further reading: [Research and source index](docs/research.md) · [System design](docs/system-design.md) · [Validation and observed behavior](docs/validation.md).

---

<div align="center">

<img src="assets/sopa.svg" width="40" alt="" />

**Sopa** — Write with purpose. Revise with evidence.

</div>

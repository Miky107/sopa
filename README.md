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

Use it for papers, essays, applications, proposals, reports, and narrative projects. The criteria follow the genre and audience: a research paper needs supported conclusions; a personal statement needs a convincing connection between experience and direction; a story needs a voice and choices that matter.

## See it in practice

| Your request | What Sopa examines |
| :--- | :--- |
| “Make this paragraph stronger.” | Its purpose, supporting material, and connection to the argument. |
| “Address these reviewer comments.” | What each concern needs and whether the revision actually resolves it. |
| “Prepare my application.” | Current requirements, relevant experience, and the case for this opportunity. |
| “Review this manuscript.” | Contribution, citations, methods, results, and the scope of its conclusions. |
| “Does this still sound like me?” | Voice, meaning, and changes to your position or certainty. |

> **Your ideas and judgments remain yours. Every edit should help you express them.**

## How it works

<div align="center">

**Purpose → Evidence → Structure → Draft → Review**

</div>

1. **Start with the reader.** Establish what you want the text to communicate and who needs to understand it.
2. **Connect the material.** Link factual claims to sources and experience, or narrative choices to the creative brief.
3. **Shape the argument.** Give sections and paragraphs useful jobs, with clear connections between them.
4. **Draft or revise.** Work at the requested depth, from a sentence correction to a substantial restructuring.
5. **Check what changed.** Review support, comprehension, voice, and meaning; identify checks that still need evidence or tools.

A small edit stays small. Research, independent readers, and document tools are used when the task and host support them.

## Writing workflows

Sopa provides two entry points:

- **`sopa`** — develop, research, draft, or edit substantive writing.
- **`sopa-review`** — critique an existing draft with prioritized, actionable findings.

### Try asking

> Use Sopa to turn these analyses into a manuscript outline. Separate what the results show from what we can only hypothesize.

Or:

> Use Sopa Review to examine this marked draft. Explain the reader problem behind each comment before suggesting changes.

You can also ask for application research, a revision of an essay, or feedback on narrative continuity. Sopa adjusts its review to the document and the sources you provide.

## Getting started

### Claude Code

Add the marketplace and install Sopa:

```sh
claude plugin marketplace add Miky107/sopa
claude plugin install sopa@sopa
```

Start a new session in your writing folder. Invoke `/sopa:sopa` or
`/sopa:sopa-review`. The installation includes both skills, their references, and
Claude's three optional specialist agents.

### Codex

```sh
codex plugin marketplace add Miky107/sopa
codex plugin add sopa@sopa
```

Start a new chat and invoke `$sopa` or `$sopa-review`. Both skills and their shared
references install together; no manual copying or local build is needed.

The marketplace lives on the default branch. There is no separate release branch
to select. Sopa uses your client's existing tools and needs no additional service,
API key, Python runtime, or server to run its writing workflows.

**Repository access:** this repository is currently private, so installers need
read access. If your GitHub access uses SSH, replace the first command for your
client with the corresponding command below:

```sh
claude plugin marketplace add git@github.com:Miky107/sopa.git
codex plugin marketplace add git@github.com:Miky107/sopa.git
```

Then run that client's install command above. On clients with a marketplace UI,
add `Miky107/sopa` as a repository marketplace and choose **Sopa** where supported.
See [marketplace setup](docs/marketplaces.md) for local development and updates.

### ChatGPT web

Build the standalone upload archives:

```sh
python3 scripts/build_packages.py
```

Where your account supports skill uploads, upload `dist/sopa-skill.zip` or `dist/sopa-review-skill.zip` and start a new chat. Each archive includes its own references.

See [ChatGPT web setup](docs/chatgpt-web.md) for the documented upload route, account-dependent availability, and file-access limits. Native agents and local hooks are separate host capabilities.

The repository marketplace is separate from the universal public plugin directory. The host supplies browsing, file access, and document tools; Sopa identifies checks it cannot perform when those tools are unavailable.

## What's inside

| Component | Purpose |
| :--- | :--- |
| **Writing skills** | Coordinate drafting and critique at the requested depth. |
| **Genre profiles** | Apply criteria for scholarly, personal, professional, and creative work. |
| **Evidence and feedback protocols** | Track support, interpret comments, and verify the effect of revisions. |
| **Optional reviewers** | Examine requirements, factual support, or reader comprehension in a focused context. |
| **Research and examples** | Document findings, source limitations, and public text–feedback–revision comparisons. |
| **Portable packages** | Build self-contained skills and a skills-only plugin archive. |

Your documents, annotations, and private case memory stay in your own workspace. This repository contains reusable instructions and public-source analysis. No credentials, hosted document store, MCP server, or automatic submission service are required by the package.

## Development

Python 3.11 or later is needed for the package tools:

```sh
python3 scripts/validate_package.py
python3 -m unittest discover -s tests -v
python3 scripts/build_packages.py
```

If Claude Code is installed, validate its plugin manifest with `claude plugin validate .`.

Source landmarks:

- [`skills`](skills) — writing workflows and shared references.
- [`.claude-plugin`](.claude-plugin) and [`.agents/plugins`](.agents/plugins) — native marketplace catalogs.
- [`agents`](agents) — optional Claude Code specialists.
- [`adapters/codex`](adapters/codex) — optional Codex agent templates.
- [`scripts`](scripts) — offline validation and reproducible distribution builds.
- [`evals`](evals) — synthetic scenarios and public comparison provenance.
- [`docs`](docs) — architecture, research, compatibility, and validation records.

The package is an initial implementation. Structural checks and distribution tests pass; native marketplace installation has also been checked in both clients. An [independent forward check](docs/forward-check-2026-11-03.md) records eight synthetic writing/review responses. A separate [native client pilot](docs/native-behavior-2026-11-03.md) records skill activation and bounded editorial observations. Broader behavioral evaluation, human-reader assessment, and ChatGPT web uploads remain pending. Read the [validation record](docs/validation.md) for the tested versions and limits.

For research degrees, Sopa distinguishes cohort admission, advertised doctoral
positions, and applicant-designed proposals. It reviews research judgment,
future direction, verified fit, supervisor enquiries, and complementary packet
roles using guidance whose authority and scope remain explicit.

Further reading: [System design](docs/system-design.md) · [Writing research](docs/research.md) · [Doctoral writing research](docs/doctoral-writing-research.md) · [Public review study](docs/public-review-study.md) · [Community observations](docs/community-research.md).

[Writing craft and reading effort](docs/writing-craft-research.md) connects selected
courses, writers, and lectures to conditional editing checks. The
[audience guide](skills/sopa/references/audience.md) distinguishes field knowledge
from private project context; a technically correct passage should also be easy
for its intended reader to follow.

The [audience pilot](docs/audience-behavior-2026-11-03.md) records both useful
decisions and remaining overediting problems. The
[recommendation review](docs/recommendation-writing-research.md) distinguishes
observed evidence, the purpose of the reference, and target-specific authorship rules.

[Proposal design research](docs/proposal-design-research.md) compares doctoral
planning guidance with publicly annotated fellowship examples, including the
difference between a promised artifact and the question it helps answer.

[Writing-sample guidance](docs/writing-sample-research.md) addresses selection,
excerpts, scholarly reasoning, and authorship. The
[readiness follow-up](docs/readiness-behavior-2026-11-03.md) records remaining
calibration failures alongside the behavior the model handled appropriately.

---

<div align="center">

<img src="assets/sopa.svg" width="40" alt="" />

**Sopa** — Write with purpose. Revise with evidence.

</div>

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

Clone this repository and load it as a local plugin:

```sh
git clone https://github.com/Miky107/sopa.git
claude --plugin-dir /absolute/path/to/sopa
```

Work in your own writing folder. Invoke `/sopa:sopa` or `/sopa:sopa-review` in the session. Three optional specialist agents are included for requirements, evidence, and fresh-reader feedback.

### Codex

Use a local plugin installation method supported by your client, or copy both skill folders into your personal skills directory after checking for existing folders with the same names:

```sh
mkdir -p ~/.agents/skills
cp -R /absolute/path/to/sopa/skills/sopa ~/.agents/skills/sopa
cp -R /absolute/path/to/sopa/skills/sopa-review ~/.agents/skills/sopa-review
```

Invoke `$sopa` or `$sopa-review`. Both source folders are needed because they share references. Optional native agent setup is described in [host compatibility](docs/compatibility.md).

### ChatGPT web

Build the standalone upload archives:

```sh
python3 scripts/build_packages.py
```

Where your account supports skill uploads, upload `dist/sopa-skill.zip` or `dist/sopa-review-skill.zip` and start a new chat. Each archive includes its own references.

See [ChatGPT web setup](docs/chatgpt-web.md) for the documented upload route, account-dependent availability, and file-access limits. Native agents and local hooks are separate host capabilities.

Sopa has no published marketplace listing. The host supplies browsing, file access, and document tools; Sopa identifies checks it cannot perform when those tools are unavailable.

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
- [`agents`](agents) — optional Claude Code specialists.
- [`adapters/codex`](adapters/codex) — optional Codex agent templates.
- [`scripts`](scripts) — offline validation and reproducible distribution builds.
- [`evals`](evals) — synthetic scenarios and public comparison provenance.
- [`docs`](docs) — architecture, research, compatibility, and validation records.

The package is an initial implementation. Structural checks and distribution tests pass; live host installation and editorial scenarios have separate pending checks. Read the [validation record](docs/validation.md) for the observed results and limits.

Further reading: [System design](docs/system-design.md) · [Writing research](docs/research.md) · [Public review study](docs/public-review-study.md) · [Community observations](docs/community-research.md).

---

<div align="center">

<img src="assets/sopa.svg" width="40" alt="" />

**Sopa** — Write with purpose. Revise with evidence.

</div>

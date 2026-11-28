# sopa system design

The architecture below describes the maintained runtime. See
[validation](validation.md) for versioned observations and current limits.

## Architecture

`sopa` is a portable writing workflow packaged as skills. A coordinator maintains
the author's brief, drafts or edits at the requested depth, and resolves feedback.
Review is mandatory: evidence and first-contact readers run as bounded subagents when the host allows, else as separate self-review passes, without a review label on the deliverable. Genre profiles change the criteria;
host adapters change the available mechanisms. Hooks are optional mechanical
helpers, not the source of editorial judgment.

The product is reusable software. Author documents, annotations, biographies,
project history, and case memory stay in the user's workspace. Nothing in the
runtime assumes a particular person, institution, country, discipline, model,
folder, or target. Publisher identity in manifests is package metadata, not an
author profile. The repository language is English; authoring can be multilingual.

```mermaid
flowchart TD
  B[Author brief and intended reader] --> G[Genre profile]
  S[Authorized sources and creative constraints] --> M[Support and structure map]
  G --> M
  M --> D[Draft or scoped edit]
  D --> R[Reasoning, reader, voice, and meaning review]
  R --> D
  R --> O[Verified export or explicit pending checks]
  H[Host capabilities] --> S
  H --> R
```

No MCP server is required for the core. Add one only for an observed gap in
source access, shared search, or permissioned persistence. A server does not
replace writing judgment and introduces credentials, hosting, and data handling.
The core must work with attachments or conversation when filesystem access is
absent, and with sequential self-review when native subagents are unavailable.

## Two entry points, multiple profiles

| Entry | Purpose |
| --- | --- |
| `sopa` | Develop, research, draft, or edit substantive writing |
| `sopa-review` | Critique existing writing without automatic full rewriting |

Profiles cover applications/proposals, scholarly manuscripts and synthesis,
professional/explanatory prose, emails and short messages, argumentative/personal nonfiction, and narrative.
Other genres use a brief-derived profile. Profiles are references, not separate
mandatory agents. Selecting a genre must not force unrelated research or amplify
a sentence-level task into a lengthy process.

### Where instructions live

Each entry point states the commitments that hold in every task: supported
facts, the author's meaning, the requested operation, delivery terms, and
authorization. It also states the delivery rules that evaluations showed were
fragile: caps covering everything returned, exact headings, and no empty fields.
The references hold genre and situation detail and are loaded only when the
task needs them, so a rule that must hold everywhere goes in the entry point.
This placement follows the
[instruction-design review](instruction-design-research.md). The
[baseline comparison](baseline-comparison-2026-11-03.md) distinguishes historical
read attempts from completed exposure; it does not establish causal benefit from
opening a reference. Essential safeguards therefore remain in the entry point
even when reference exposure is absent or unknown. In the Claude Code runs,
sessions opened a reference in roughly one in ten cases despite an explicit
reading instruction (11 of 86 after the instruction, from 6–8); native Codex
sessions read them through shell commands. An old task preamble that discouraged
reads was ruled out as the cause: removing it left the rate low. Treat reference reading as
unreliable on Claude Code, not as a dependable stage. References over 100 lines open with a
contents line, and [worked examples](../skills/sopa/references/examples.md) show
the intended judgment without becoming templates.

For factual work, connect brief/requirements → evidence → claims → passages.
For creative work, connect brief → world/character constraints → choices → reader
effects. Invention belongs to creative tasks; real sources, achievements, data,
and attributed quotations remain factual responsibilities.

## Writing contract

Establish purpose, audience, genre, language, venue if relevant, draft stage,
requested edit depth, source boundaries, length/format, and author intent that
must remain. Infer from context before asking. A local copyedit can establish
these implicitly; a manuscript benefits from an explicit contribution and support
map. Distinguish copyediting, line editing, substantive editing, and development.

The editor must not silently change stance, causal strength, uncertainty,
attribution, scope, numbers, or conclusions. Compare original and revised meaning.
Substantive changes can be valuable when requested, but must be visible. Smoothness
and brevity are not substitutes for meaning preservation or comprehensibility.

## Workflow and state

1. Establish the brief and needed work. Research formal requirements only where
   relevant, using current original sources and clear access limits.
2. Inventory authorized material. Distinguish direct findings, testimony,
   assumptions, interpretation, preliminary results, and planned work.
3. Choose the central question, argument, request, contribution, or narrative
   purpose. Map paragraphs/sections to their functions and support.
4. Draft or edit at the authorized depth. Preserve gaps instead of filling them
   with plausible facts. Keep strong original passages.
5. Review every text (evidence and first-contact reader, scaled to the text), resolve material findings, and recheck meaning.
6. Prepare the requested format; inspect it where tools permit and report pending
   checks. Return clean copy separately from internal editorial notes.

State is optional and case-scoped. The logical records are brief, requirements,
evidence, claims, creative constraints where needed, outline, feedback, and export.
See [state contract](../skills/sopa/references/state.md). Changes invalidate checks
that depend on them. A new revision does not inherit every earlier clearance.
A conversation handoff can replace persisted files.

## Genre-specific quality

| Profile | Additional criteria |
| --- | --- |
| Application | Accurate preparation and contribution, verified target fit, complementary documents, prompt coverage |
| Proposal | Supported problem and novelty, feasible method, resources, risks, milestones, evaluation |
| Manuscript | Contribution supported by actual results/proofs, accurate citations, methods, uncertainty, limitations, consistent abstract and conclusions |
| Literature synthesis | Faithful comparisons, source scope, disagreements and gaps, a real synthesis rather than a source list |
| Professional explanation | Reader decision/task, factual clarity, actionable structure, assumptions and uncertainty |
| Narrative | Voice, viewpoint, continuity, agency, consequences, and intended emotional or intellectual effect |

A manuscript review is not validation of the research. A fictional character's
claim is not automatically the author's factual assertion. A concise report needs
no autobiographical hook. Genre conventions can justify deliberate repetition,
passive voice, headings, nonlinear structure, or explicit explanation.

## Feedback and reviewers

Extract annotation content as well as document text. Identify whether two files
are the same draft with comments or different drafts. Anchor each comment and
classify its role: correction, formal requirement, reasoning/structure problem,
reader reception, style preference, or ambiguity. Adopt, adapt, decline with a
reason, clarify, or leave pending. Do not turn one reviewer's advice into a global
writing law. See [feedback protocol](../skills/sopa/references/feedback.md).

Native roles (used for the mandatory review when permitted): requirements researcher, evidence auditor, skeptical reader.
Developmental editing, whole-document consistency, and format checks remain
coordinator passes or tools. For manuscripts, add scholarly review lenses; for
fiction, use continuity and narrative lenses. Separate roles need not imply
additional agents or model calls. Use one writer for shared files.

A fresh reader receives current draft, brief, and audience context without writer
rationale or prior scores where possible. Return observed comprehension and
passage-grounded objections. Shared models and training can share biases; resolve
findings using support and purpose rather than votes. Name self-review when the author asks or required independence; attach no review label to the text.

## Pattern review and research

[Research](research.md) distinguishes empirical papers, institutional guides,
community anecdotes, and design proposals. The [45-pattern taxonomy](../skills/sopa/references/patterns.md)
checks semantic drift, empty reasoning, processing load, repetitive rhetoric, and
narrative overdetermination, plus the stock phrasing, format and delivery-note
signs that WikiProject AI Cleanup tracks. Each row says when a form is appropriate.

A pattern is a diagnostic lead, never proof of AI authorship. Do not inject errors,
random cadence, slang, fake experience, or irrelevant detail. Do not remove useful
technical terms or make every author's style converge on the plugin's preferences.
There is no complete, timeless list of AI-writing patterns. Corpus-level studies
cannot establish an individual document's origin or the best revision.

## Readiness and stopping

Findings need location, criterion/source, concrete effect, severity, confidence,
and repair. Separate blockers, major/minor issues, and suggestions. Do not require
a fault quota or assign acceptance probabilities. Readiness means relevant checks
were done and known material defects addressed, with remaining limits visible.

Stop at the requested scope. After two broad rounds without new evidence, expose
remaining tradeoffs before expanding review. New evidence can justify more work.
The author owns the final position, voice, and decision to publish or submit.

## Distribution and implementation status

Clients install a generated `marketplace` branch that CI rebuilds when the
manifest version changes; it contains both skill folders, all shared resources,
the native agents and the catalogs for Claude and Codex. The default branch is
the development source and carries only the catalog that points at that branch.
See [marketplace setup](marketplaces.md).

Shared skill source supports Claude and Codex. Web builds make each skill
self-contained, eliminating sibling-reference assumptions during individual
uploads. A skills-only plugin archive provides a separate distribution artifact.
See [web setup](chatgpt-web.md) and [compatibility](compatibility.md).

Implemented: instructions, genre profiles, annotated-feedback protocol, pattern
catalog, native optional adapters, offline package checks, and reproducible archive
builds. Not implemented: automatic editorial grading, experiments, citations
validation service, local hooks, MCP, hosted memory, or publication/submission.

Next: run synthetic editorial scenarios across available hosts and compare with
human readings. Add automation only when a recurring mechanical failure is
observed. Hooks could mark stale reviews or check declared limits, but must be
case-scoped, bounded, transparent, and optional. They cannot decide authorial voice
or turn model scores into a compulsory rewriting loop.

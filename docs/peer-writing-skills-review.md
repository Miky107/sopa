# Lessons from peer writing skills

Reviewed 3 November 2026. This compares source instructions, not measured writing
quality. Ten public skill entry files and three supporting files were inspected,
plus selected sections of two installed first-party skills. Public files were
refetched at fixed revisions and matched the initially read contents. Exact
paths, revisions, hashes and access depth are in the
[source inventory](writing-skill-source-review.json). No peer skill was installed
or benchmarked against Sopa; third-party scripts were not executed or audited.

## Comparison and decisions

| Source | Useful decision | Sopa disposition and limit |
| --- | --- | --- |
| Anthropic [doc-coauthoring](https://github.com/anthropics/skills/blob/ca45fc496a3436251f191354091d557da31c15b5/skills/doc-coauthoring/SKILL.md) | Transfer context, refine locally, then ask a fresh reader questions about the document. | Make the existing reader pass answer concrete questions with evidence. Preserve its context separation. Do not import fixed question/brainstorm quotas, mandatory stage approvals, or readiness based only on another model's answers. |
| Anthropic [internal-comms](https://github.com/anthropics/skills/blob/ca45fc496a3436251f191354091d557da31c15b5/skills/internal-comms/SKILL.md), with its general-comms example | Route by communication type before loading format and tone guidance. | Already covered by genre routing. Company-specific conventions belong in an authorized case, not in a universal plugin. No extra corporate templates added. |
| Anthropic [docx](https://github.com/anthropics/skills/blob/ca45fc496a3436251f191354091d557da31c15b5/skills/docx/SKILL.md) and [pdf](https://github.com/anthropics/skills/blob/ca45fc496a3436251f191354091d557da31c15b5/skills/pdf/SKILL.md) | Distinguish creation from editing; preserve structural document features and inspect actual output. | Already covered by source-format guidance and host-tool routing. Renderer availability, command paths and installed packages are environment facts, not portable assumptions. Their helper implementations were not reviewed here. |
| OpenAI [notion-research-documentation](https://github.com/openai/skills/blob/49f948faa9258a0c61caceaf225e179651397431/skills/.curated/notion-research-documentation/SKILL.md), including citations guidance | Search, fetch, synthesize around the reader's decision, and keep source links near claims. | Existing claim/source traceability applies across hosts. Notion mention syntax, fixed report sizes and publishing actions remain specific to that connector; no Notion dependency or automatic setup added. |
| OpenAI [notion-knowledge-capture](https://github.com/openai/skills/blob/49f948faa9258a0c61caceaf225e179651397431/skills/.curated/notion-knowledge-capture/SKILL.md) | Keep decisions, alternatives and rationale linked as information evolves. | Existing optional case state and continuity register cover this. Saving or creating shared pages remains dependent on the author's requested destination and authorization. |
| OpenAI [pdf](https://github.com/openai/skills/blob/49f948faa9258a0c61caceaf225e179651397431/skills/.curated/pdf/SKILL.md) | Separate extracted-text checks from visual layout verification; rerender meaningful changes. | Already covered. Keep actual renderer checks separate from prose quality and field integrity; do not assume this skill's directories or dependencies exist in another host. |
| Installed first-party documents and write-like-me skills | Preserve supplied document style; inspect actual writing samples before matching voice; keep style separate from old substance. | Add an explicit sample-content boundary to writing.md. Only selected source sections were read. No private writing search or reference retrieval was performed for this review. |
| Community [K-Dense scientific-writing](https://github.com/K-Dense-AI/scientific-agent-skills/blob/a25cf9ec00e2745d03f8704acf6f6919694ccd9a/skills/scientific-writing/SKILL.md) | Separate evidence, prose, consistency checks and scientific approval; distinguish reporting coverage from validity. | Already present in the academic, evidence and review guidance. Do not require its complete registry stack for a paragraph edit. Its policy references and optional local audits were not independently verified or run here. |
| Community [Content Research Writer](https://github.com/ComposioHQ/awesome-claude-skills/blob/be2a406907dbc61b73e6827ded415c96139d13a2/content-research-writer/SKILL.md) | Work section by section and evaluate whether openings serve the intended reader. | Existing craft guidance covers this. Hook illustrations introduce personal events and numbers absent from the supplied opening; treat these as unverified illustrations, never facts to transplant. Avoid compulsory content-marketing structure and publication verdicts. |
| Community [Humanizer](https://github.com/blader/humanizer/blob/0ef9fe5bc3572734fd3ae6c448fe00a30cd5dcf0/SKILL.md) | Inspect repeated structure and whole-paragraph effects, preserve voice, and recheck meaning after edits. | Existing contextual pattern taxonomy covers this. Do not import universal punctuation bans, single-sighting edit triggers or unsupported pattern rankings. One formatting example introduces a research attribution absent from its input; every example still needs a factual audit. |

These are practical workflow sources, not validation studies. Vendor provenance,
repository popularity and polished examples establish no human-reading benefit.
The [Anthropic repository README](https://github.com/anthropics/skills/blob/ca45fc496a3436251f191354091d557da31c15b5/README.md)
also distinguishes its source-available document skills from open-source examples
and cautions that product implementations may differ. No implementation or
third-party instruction file is copied into Sopa's distribution.

Current [OpenAI skill guidance](https://developers.openai.com/plugins/build/skills)
supports focused workflows with conditional references and existing tools. That
fits Sopa's present architecture; this review supplies no reason for additional
always-on hooks, mandatory agents, connector setup, or author-profile storage.

## Two bounded changes

The existing optional reader pass now asks for an answer and supporting passage
for a relevant reader question. Supported, partly supported and unanswered are
different outcomes. Expected answers stay with the coordinator; an unneeded
abstention can be a defect too. A model diagnosis remains separate from human
comprehension or acceptance. The Claude reader and Codex template carry the same
instruction; this does not enable host delegation automatically.

The voice pass now requires actual sample text before claiming a match, separates
quoted or collaborators' writing, and carries over style choices without old
facts or commitments. Authorized supplied examples remain sufficient; the plugin
does not require a personal-history connector.

Both changes are deliberately conditional. An ordinary sentence edit keeps its
scope. Source routing, citation integrity, local revision and export QA already
exist, so duplicating peer workflows would add overhead without established gain.

Initial native probes exposed a separate wrapper gap: the standalone reader did
not explicitly inherit the main skill's supported-fact rule for its proposed
repairs. It suggested a concrete year absent from the draft, despite qualifying
that suggestion, and added speculative edge cases. The wrapper now limits repairs
to supplied facts or explicit questions/placeholders and requires a demonstrated
reader-task consequence. Its matching Codex template has the same safeguard.

## Validation boundary

[Developmental fixtures](../evals/fixtures/peer-skill-learning-packet.json) cover
complete and incomplete reader answers and a stale-fact style sample. The native
probe record and observed limitations belong in the validation record; passing
these examples would not measure general effectiveness or a causal improvement.
No human participants, other people's accounts or private application documents
were used. Historical 0.4.32 results retain their original runtime identity.

The [repair follow-up](../evals/fixtures/peer-reader-repair-followup.json) is
explicitly developmental: it was authored after the first probe's failure, then
run once with the updated wrapper. Neither it nor the initial packet is an
independent holdout or a matched before/after study.

[Observed outputs](../evals/results/peer-skill-probes-2026-11-03.json.gz) include
failures as well as useful behavior: PS01 suggested an unsupported concrete year
and PR01 changed ID into photo ID. The follow-up therefore did not close repair
grounding, even though missing details mostly remained placeholders. PS03 kept
the new update's facts and planned status in 22/65 words. These are coordinator
assessments of four model calls, with no baseline or human-reading result. Final
wording making the wrapper's report lenses optional was mechanically checked,
not behaviorally re-evaluated.

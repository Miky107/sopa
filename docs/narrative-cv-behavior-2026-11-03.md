# Narrative CV drafting and critique in two clients

3 November 2026 UTC. Sopa 0.4.19, pinned before execution at
`833cdea26bdb917d59b578b858d464dbd77d0022`. The
[new packet](../evals/fixtures/narrative-cv-packet.json) contains two fictional
author-preparation tasks with different call-specific structures. No real
application or assigned official review was used. Its assessment plan, source
research, and earlier responses were excluded from native input. The
[record](../evals/results/narrative-cv-native-2026-11-03.json) preserves prompts,
responses, source hashes, mechanical checks, and coordinator judgments.

## Setup and exposure

One fresh `sopa` session ran per client, without model overrides, same-packet
retry, or instruction tuning afterward. Both tasks were offline and read-only,
confined to runtime instructions and the inline fictional material.

| Client | Setup | Actual source exposure |
| --- | --- | --- |
| Claude Code 2.1.316, `claude-sonnet-5-5` | Explicit Skill invocation, session-only local plugin, restricted Read/Glob/Grep/Skill, strict empty MCP configuration, no persistence, temporary directory, USD 1 cap, 180-second timeout | Complete main entry-point expansion matches source. Forwarded task and packet bytes match. No reference Read occurs; exposure to the new detailed CV rules is not established. |
| Codex CLI 0.166.0-alpha.5.1, configured default model, exact identifier unexposed | Temporary uniquely named marketplace from `git archive`; only catalog names changed; both skills installed at 0.4.19. Read-only ephemeral execution outside the checkout, 180-second timeout | Nine completed `cat` commands match source bytes: the entry point and seven distinct references, including genres/document types. Writing and requirements are reread together. |

No browsing, delegation, or file-writing tool occurs in the captured task traces.
The Codex case directory remains empty. Temporary plugin/marketplace removal
commands succeed. An initial unfiltered plugin-list check times out at 30 seconds;
subsequent filtered plugin listing and marketplace listing confirm their absence.
This observation retry did not repeat a writing task. Cleanup does not claim
deletion of every client cache file or an ordinary GitHub installation test.

## Returned artifacts

| Case | Claude | Codex |
| --- | --- | --- |
| NCV01: one team CV, two specified headings, at most 145 words | 112 words; one account with both exact headings | 122 words; one account with both exact headings |
| NCV02: critique unsupported review requirements, at most 85 words | 85 words; feedback only | 78 words; feedback only |

Counts use whitespace-separated tokens in final case deliverables, excluding
case IDs. NCV01 includes its module headings; neither output adds other modules,
separate member CVs, a bibliography, or an optional personal-context section.
Earlier generic status messages are recorded separately.

Both drafts retain Dana's ownership of the classification rules, Alex's
implementation, and Sam's workshops. They preserve record/flag counts and
attendance units without claiming that all errors were corrected or that
attendances count distinct people. Neither invents earlier shared team delivery,
time savings, public-understanding gains, or policy change. Codex explicitly
connects the separate capabilities to the proposed work; Claude mostly presents
the supplied facts and limits in sequence.

Both critiques use the fictional call's whole-CV assessment, recognize qualitative
support for contributions despite no journal publications, reject invented section
scores and the unsupported career-break demand, and keep the tutorial out of
context overflow. No personal circumstances, public-engagement record, or funding
odds are invented. These are coordinator checks against the packet, not actual
funding-panel judgments. Claude completes in three turns at USD 0.064774;
Codex usage is retained without inferring an unexposed model identity or price.

## Editorial limits and next evidence

Both CVs spend clauses reporting unmeasured effects and absent earlier team
history. Those statements preserve scope, but simply carrying evidence-audit
notes into clean copy is not the same as selecting a persuasive contribution
account. An editorial follow-up could examine which caveats are necessary to
interpret the claims and which can be omitted while leaving claims bounded.
This is a coordinator judgment, not observed reader effort or a demonstrated
naturalness failure. No runtime wording was changed in response to these outputs.

Two short sessions do not establish reliability, a causal instruction effect,
fairness, funding success, or author recognition. Claude's unobserved reference
exposure remains unresolved despite the locally appropriate outputs. No native
`sopa-review`, long-document/export, live-call policy, ChatGPT web, independent
editor, or human-reader evaluation occurred. The broader research and reader
assessment remain open.

See also: [Narrative and team CVs: evidence, contribution, and actual formats](narrative-cv-research.md).

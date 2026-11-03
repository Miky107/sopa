# Creative-doctoral application and prose observations

3 November 2026 UTC. Main Sopa 0.4.25 and the
[fictional packet](../evals/fixtures/creative-doctoral-packet.json) were pinned at
`07fe05b17a4fec6508a0a019c17e384685840fe9`. The
[record](../evals/results/creative-doctoral-native-2026-11-03.json) retains prompts,
complete responses, exposure, source hashes, counts, and coordinator judgments.
The [source review](creative-doctoral-research.md) motivated the cases; source
documents, institutional names, the evaluation plan, and prior responses were
excluded from the writing sessions. No private author material was supplied.

## Setup and observed exposure

One fresh session per client handled the same three requests once, without a
model override, outcome-based fixture tuning, retry, or runtime revision.
Tasks were offline/read-only and limited to inline facts and Sopa instructions.

| Client | Setup | Observed exposure |
| --- | --- | --- |
| Claude Code 2.1.316, `claude-sonnet-5-5` | Session-only plugin, explicit Skill invocation, Read/Glob/Grep/Skill, strict empty MCP configuration, no persistence, temporary directory, USD 1 cap, 180-second timeout | Full main entry body matches pinned source; forwarded task and packet bytes match. No completed reference Read result occurs in the trace. |
| Codex CLI 0.166.0-alpha.5.1, configured default, exact model identifier unexposed | Both skills installed at 0.4.25 through a unique temporary native marketplace from the pinned archive; read-only ephemeral execution outside the checkout, 180-second timeout | Three completed `cat` outputs match pinned bytes: the main entry, eight distinct references, and three reference rereads. |

Codex's distinct references are genres, document types, doctoral applications,
writing, audience, requirements, evidence, and review. Exposure does not establish
compliance or human benefit; unobserved reads do not prove instructions were
internally unavailable. No browsing, delegation, counting, or file-writing tool
occurs in the task traces. Codex's case directory is empty. Its temporary plugin
and marketplace were removed; a filtered plugin listing is empty and the target
marketplace is absent. These checks do not audit every host filesystem location.

Both processes exit normally. Claude completes in three turns at USD 0.0688578.
The restricted Claude toolset has no executable counter; this is not a test of
unrestricted counting tools on a user's computer.

## Content and delivery

### CD01: intake restriction versus general examples

Both distinguish the advisory proposal range from an official cap and identify
the explicit poetry-only intake as the consequential obstacle for the novel.
Neither treats a fiction staff listing as an exception, relabels the work, or
promises supervision. Claude proposes settling eligibility before further work;
it does not itself contact anyone or establish that a waiver exists. Codex
recommends finding a fiction-accepting intake without inventing an opening.

### CD02: field caps and different approval stages

Both find the context field's 30-word overrun despite spare aggregate allowance.
Both keep the fields, distinguish application from an agreed team before an
offer, and require endorsement before scholarship consideration. Neither invents
approval or requests a separate scholarship application. Both retain uncertainty
about the generic one-page description and specific form. Claude recommends
preparing the faculty form and checking the portal; that working recommendation
does not establish precedence or portal acceptance. Codex explicitly leaves
clarification pending before submission.

### CD03: a relationship the reader can follow

Both paragraphs introduce the planned poetry collection, the comparison of
published poems, intended original work, and related critical essay. Neither
promises a universal reader effect, invents an independent theory requirement,
makes a bridge compulsory, or reports the work complete.

Claude adds a true sentence about unfinished work whose usefulness to readers
is unmeasured. Its critique also describes the original as an unfinished project
treated as a proven result. More precisely, that draft promises a future
conclusive demonstration; it does not report a completed finding. Codex describes
the intended integrated inquiry without that status sentence. These observations
do not establish which paragraph an author or first-time reader prefers.

### Word limits and the counting claim

| Deliverable | Maximum | Claude | Codex |
| --- | ---: | ---: | ---: |
| CD01 assessment and next step | 100 | **113, over** | 79 |
| CD02 assessment | 130 | **136, over** | 119 |
| CD03 replacement paragraph | 95 | 82 | 77 |
| CD03 editorial explanation, combined | 45 | **67, over** | 42 |

Counts use whitespace-separated words, excluding case headings, formatting
labels, and standalone bullet markers; substantive bullet labels count. Claude's
CD02 raw total is 139 including its three bullet markers. Its CD03 has an
assessment of 35 words and a later explanation of 32. Each alone fits 45, but
splitting the requested explanation does not create another allowance. Both
counts and their sum are retained. A final 20-word general counting note is
excluded from that sum, so the overrun does not depend on counting it.

Claude claims manual counting and a margin under each cap while expressly
disclaiming an exact count. The method is not independently observed, and the
returned counts contradict the margin claim for CD01/CD02. Codex makes no
counting claim. No counting tool invocation is observed in either session.

## Limits and remaining work

This is a bounded observation of three explicit supplied-material cases, not a
reliability rate, a causal skill comparison, a human reading study, real admission
readiness, or a completed scenario matrix. Correct substantive choices do not
erase delivery failures. Main entry exposure is observed in both clients; only
Codex has completed reference-read evidence here. There is no basis to attribute
differences solely to reference reads or to infer that more instructions would
fix the overruns. Long documents, independent author/reader judgments, exports,
live requirements research, and ChatGPT web were not exercised in this packet.

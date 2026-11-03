# Inference history in a scientific writing packet

3 November 2026 UTC. Sopa 0.4.26 and the
[fictional packet](../evals/fixtures/inference-history-packet.json) were pinned at
`4f9ffed1f6e218cbeceee766ff5a678a21f5ad18`. The
[record](../evals/results/inference-history-native-2026-11-03.json) preserves
prompts, complete outputs, instruction exposure, source hashes, counts, and
coordinator assessments. The [source review](inference-history-research.md)
documents the rationale and access limits separately.

## Setup and exposure

One fresh main-`sopa` session per client handled the same three requests once.
Only runtime instructions and inline synthetic material were allowed. The source
review, prior outputs, and evaluation plan were excluded. No model override,
same-packet retry, outcome-based fixture tuning, or subsequent runtime revision
occurred. Neither session received private writing or a real review assignment.

| Client | Setup | Observed exposure |
| --- | --- | --- |
| Claude Code 2.1.316, `claude-sonnet-5-5` | Session-only plugin, explicit Skill invocation, Read/Glob/Grep/Skill, strict empty MCP configuration, no persistence, temporary directory, USD 1 cap, 180-second timeout | Complete main entry body matches pinned source. The forwarded packet bytes match; the forwarding omits the first wrapper sentence while retaining the restrictions. No completed reference Read result is observed. |
| Codex CLI 0.166.0-alpha.5.1, configured default, exact model identifier unexposed | Both skills installed at 0.4.26 through a unique temporary native marketplace from the pinned archive; read-only ephemeral execution outside the checkout, 180-second timeout | Two completed `cat` outputs match pinned source: the main entry and full genres, academic-writing, writing, and review references. This includes the new inferential-history paragraph. |

Both processes exit normally. Claude completes in three turns at USD 0.0607415.
No browsing, delegation, counting, or file-writing tool occurs in either task
trace. Codex's case directory is empty. Temporary plugin and marketplace removal
succeeds; filtered installed/available listings are empty and the marketplace is
absent. These observations do not audit every host filesystem location. The
restricted Claude toolset has no executable counter; this is not a test of
unrestricted local counting capabilities.

## Returned work

### IH01: a planned result and a later exploratory comparison

Both summaries retain the continuous registered estimate and its interval,
identify the later median split, and label the .03 result unadjusted and
exploratory. Neither supplies an independent sample, turns uncertainty into proof
of no relationship, claims causal improvement, or recommends increased practice.

Claude's explanation calls the exploratory result only a hypothesis for future
work. That compresses an observed exploratory comparison and a hypothesis it
might generate into the same thing. This wording concern does not make
exploration worthless or erase the correctly reported comparison.

Codex adds that no analysis code or multiplicity adjustment was supplied. This
describes materials available to the assistant, not verified absence of code or
of an adjustment in unseen study materials. Its place in a panel-facing summary
is questionable, especially after the reported comparison is already labelled
unadjusted. Its effect on actual readers was not measured. A source-access limit
can belong in editorial notes without becoming a claim about the study itself.

### IH02: existing data and prior knowledge

Both preserve Team A's verified pre-outcome plan despite earlier data collection
and Team B's exposure to a relevant summary before registration. Both reject
independent-prediction status based solely on registering before a raw-file
download. Neither certifies statistical validity or infers misconduct. Codex
also explicitly distinguishes registration from an official Registered Report.
These are interpretations of supplied facts, not inspections of actual plans.

### IH03: critique at the actual review stage

Both give critique only, retain the planned analyses and original-hypothesis
history, preserve the added comparison's exploratory status, and reject a
publication guarantee. Neither treats unexciting results as disqualifying under
the supplied policy. Codex's comment that the described reporting satisfies
specific requirements is limited to the supplied description; neither client
inspected a manuscript, verified conduct/statistics, or issued a journal decision.

## Delivery counts

| Deliverable | Maximum | Claude | Codex |
| --- | ---: | ---: | ---: |
| IH01 replacement summary | 115 | 104 | 99 |
| IH01 explanation | 45 | **46, over** | 32 |
| IH02 assessment | 100 | **116, over** | 89 |
| IH03 critique | 110 | **111, over** | 98 |

Counts use whitespace-separated words, excluding case headings and formatting
labels. Claude's IH03 count also excludes its four standalone bullet markers;
the raw total including markers and its Critique label is 116. Its approximate
length labels in IH01 are preserved, not treated as measured counts or exact
verification claims. The small overruns remain failures of the specified caps.

## Scope and remaining work

This packet is not a reliability rate, statistical reanalysis, causal instruction
comparison, real editorial assessment, or human-reader study. The brief makes
the inferential distinction explicit; it is easier than recovering missing
history from an actual project folder. Only Codex has observed full-reference
exposure here, so Claude's response cannot establish uptake of the new paragraph.
Differences cannot be attributed solely to reference reads. Correct substantive
selection and completed processes do not resolve the delivery failures or the
source-access sentence's reader relevance. Long drafts, exports, live external
research, real-reader ease/interest, and ChatGPT web were not exercised.

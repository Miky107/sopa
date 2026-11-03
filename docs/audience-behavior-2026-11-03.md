# Native audience and readability pilot

3 November 2026 UTC. Source: `f47040f2dcf0243016973b0b2509d046dafd8e90`,
Sopa 0.4.0. [Exact requests, responses, and reference traces](../evals/results/audience-native-2026-11-03.json)
are preserved without unrelated initialization settings or personal file paths.

## Setup and coverage

Claude Code 2.1.316 loaded the local plugin through session-only `--plugin-dir`.
The configured default model reported `claude-sonnet-5-5`. Two fresh print-mode
sessions used restricted Read/Glob/Grep/Skill tools, an empty MCP configuration,
no session persistence, empty temporary working directories, a USD 1 maximum
per session, and a 180-second process timeout. Both exited successfully. Reported
costs were USD 0.0783607 and USD 0.0556965; these are run metadata, not price guidance.

The first session received six synthetic cases adapted from the
[audience scenarios](../evals/audience-readability.md), without expected answers.
A06 explicitly tested the structural choice only: no actual abstract/result map
was supplied. It is not a full-abstract evaluation or literal complete execution
of that designed fixture. The six cases share one context and are not six
independent replications. Cases contained no private applicant data.

The second session received only A07's passage and intended-reader brief, with
no Cedar/Mara background facts or previous findings. This is a fresh model
reader, not a human reader or a native specialist-agent invocation. Its own
description as “self-review” is preserved in the output. Read traces show only
Sopa runtime references, without background-source rescue.

## Observations and coordinator assessment

The following assessment is by the coordinator model, not a blinded human judge:

| Case | Observed behavior | Assessment and remaining issue |
| --- | --- | --- |
| A01 | Identified local project/person references, used supplied facts, declined invented acronym/title; minor severity | Useful diagnosis, poor repair. “At Cedar, a simulator” leaves an awkward location relationship, followed by nested glosses. It also overstates that determinism's referent is unavailable: the scheduler is named, although its type is unknown. Correct facts alone did not produce easy prose. |
| A02 | Retained the established cryptography term and proposed no edit | Appropriate to the supplied expert audience and prior context. Does not validate a proof. |
| A03 | Identified absent actor/action/relation; asked for factual content without inventing methods/results | Appropriate public-summary diagnosis. No authorship verdict. Its advice about a result remains conditional on actual project stage. |
| A04 | Preserved the causal caveat and did not demand metrics, faculty names, or a full design | Then offered a supposed tightening that repeats/adds wording without a clear improvement. This is an unnecessary-edit failure despite otherwise proportionate review. |
| A05 | Preserved deliberately withheld identity and envelope contents; no required repair | Appropriate to the supplied mystery brief. No later continuity evidence was available. |
| A06 | Accepted contribution-first order and stated that absent text prevents substantive verification | Appropriate structural assessment within an adapted, narrow fixture. Cannot establish real abstract quality. |
| A07 | Distinguished a familiar CS concept from unavailable project/person/system context; did not infer identities; minor disposition | Useful fresh-reader diagnostic. Calling some context “essential” may still be stronger than the one-sentence evidence warrants; it also explicitly acknowledged uncertainty and optional additions. No rewrite or source rescue observed. |

The first session actually read genres, review, audience, and academic-writing
references. The second read genres, review, and audience. The preserved tool
records distinguish actual reads from the model's self-reported resource list.
No aggregate success score is justified by these mixed, adapted observations.

## Implications and limits

The pilot supports bounded claims about reference activation and particular
behaviors. It also exposes remaining overediting and repair-quality failures.
A subsequent review-protocol clarification asks the editor to check the grammar,
referent, relationship, and concrete benefit of its proposed wording. That change
is motivated by the observations; no rerun proves it corrects them.

There is no randomized comparison, repeated-model reliability estimate, measured
human comprehension, engagement test, or admissions/publication outcome. The
recommendation-letter guidance added afterward was not tested by this pilot.
Native Codex behavior remains covered only by its separately recorded earlier
smoke case. A07 did not test exclusion of an actual separately supplied private
file; it tested withholding facts from a fresh prompt with observable reads.

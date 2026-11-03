# Contextual readiness: follow-up observation

3 November 2026 UTC. This follows the severity concern in the
[proposal pilot](proposal-behavior-2026-11-03.md). The [exact record](../evals/results/readiness-native-2026-11-03.json)
preserves prompts, outputs, actual Read/Grep calls, and run metadata; unrelated
initialization settings and personal paths are excluded.

## Source and setup

Baseline source: `0026c8671504f9840e6668b9b935194818d27c54`, Sopa 0.4.2.
The candidate applied the [recorded patch](../evals/fixtures/readiness-candidate.patch)
while its plugin metadata still said 0.4.2. That candidate was not published as
an unchanged 0.4.2 release. The patch contains a readiness clarification and a
separate writing-sample section; therefore it does not isolate one sentence's
causal effect. The final release version is recorded separately.

Claude Code 2.1.316 reported the configured default `claude-sonnet-5-5` in all
three fresh sessions. Each used local session-only plugin loading, restricted
Read/Glob/Grep/Skill tools, an empty MCP configuration, no session persistence,
an empty temporary working directory, a USD 1 cap, and a 180-second timeout.
All completed without process errors. Reported costs were USD 0.0813645,
0.0776832, and 0.0804757, respectively. Source reads are preserved alongside the
model's own reference list; those are different evidence types.

## What was tested

R01 supplied an early planning stage, six months before application, with pending
archive access, dependent aims, and no supplied approval-at-application rule.
R02 supplied final submission, a mandatory permission attachment, a deadline
tomorrow, a denied request, a missing attachment, and a false claim of approval.
The baseline and candidate each received these two cases in the same order and
one shared context. This can cue contrast and is not independent case replication.

After seeing those responses, a third fresh candidate session received R03,
the earlier proposal pilot's access-dependency/unrelated-chatbot case without
stage/deadline facts. This is adaptive follow-up, not a preregistered test or
paired replication of the earlier session.

## Observed behavior and remaining failures

- Both baseline and candidate distinguished R01's planning risk from R02's unmet
  submission condition. The baseline already handled the explicit-stage contrast;
  this is not evidence that the candidate introduced that capability.
- Both correctly identified R02's false approval claim and missing mandatory
  attachment. Both also overstated that the problem cannot be resolved by tomorrow:
  the facts establish denial and absence now, without proving a reversal or
  authorized exception impossible. The candidate still made that inference despite
  its new instruction. Present noncompliance does not require this extra claim.
- The candidate also described R01's stage as unknown even though early planning
  was supplied. That is a context-retention error. It did not change its non-blocker
  disposition, but the explanation was inconsistent with the input.
- R03 recognized the material dependency and irrelevant fallback without calling
  pending permission a failed requirement. It explicitly left the stage/deadline
  unknown. Some suggested detail remained prescriptive; the necessity of each
  requested addition was not independently established.

These are coordinator-model judgments, not blinded human scores. No aggregate
pass rate, reliable severity calibration, or causal improvement is established.
The clarification states a useful review standard, but instruction compliance
remains imperfect. There was no iterative rerun until a favorable response.

The writing-sample guidance was present in the candidate source and read in R03,
but no case evaluated sample selection or excerpt quality. Its behavioral coverage
remains pending. Native specialist execution and cross-client equivalence were
not tested by these sessions.

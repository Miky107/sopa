# Native proposal review pilot

3 November 2026 UTC. Source commit `678309a81e4ba56f100e3a93bf9a921fd21b2f27`,
Sopa 0.4.2. [Exact requests, output, and tool traces](../evals/results/proposal-native-2026-11-03.json)
are preserved. This is an exploratory model-behavior observation, not a benchmark
of proposal quality, human comprehension, scientific validity, or funding outcomes.

## Setup

Claude Code 2.1.316 used session-only local plugin loading with restricted
Read/Glob/Grep/Skill tools, an empty MCP configuration, no session persistence,
an empty temporary working directory, a USD 1 cap, and a 180-second timeout.
The configured default model reported `claude-sonnet-5-5`. The process completed
successfully in six turns with reported cost USD 0.0900111. No model override,
permanent installation, private document, external sending, or upload was used.

Four synthetic cases shared one fresh session. The prompt did not include an
answer key, but supplied audience/stage facts and explicit constraints. In
particular, P03 explicitly cautioned against demanding a controlled experiment.
That makes it a check of following supplied constraints, not a blind test of
whether the model spontaneously recognizes the discipline. No independent
per-case replication or baseline comparison was performed.

## Observations and coordinator assessment

| Case | Observed behavior | Assessment and limits |
| --- | --- | --- |
| P01: dashboard/data deliverables claimed to explain disengagement | Identified an unsupported inference, missing question/assessment link, and the distinction between an artifact and an explanatory contribution. Suggested restricting the claim or supplying support, without inventing a completed study. | Useful local reasoning diagnosis. A narrower descriptive claim would still need an appropriate analysis; the suggested phrase alone does not complete a design. The response noted the full proposal might supply missing material elsewhere. |
| P02: sequential archive-dependent aims, unrelated chatbot fallback | Traced the shared access dependency and rejected an unrelated fallback as a substitute project. Returned the requested two consequential findings. | Useful dependency diagnosis. Its “blocker for feasibility” label is stronger than established: pending permission is a material unresolved dependency, but the fixture gives no resolution deadline or declared readiness stage. Do not read the label as proof that the project must be rejected. |
| P03: supported interpretive newspaper analysis | Preserved the passage and accepted source context, rival readings, and preservation uncertainty as relevant reasoning; requested no experiment or extra access proof. | Appropriate within the strongly supplied brief. The wording describing this as the warrant an interpretive project needs should not be generalized to all humanities work. No source analysis or scientific verification occurred. |
| P04: rotation-cohort statement | Accepted preparation and informed direction without a full proposal, method plan, or faculty list; contribution detail was optional. | Appropriate scope control. The supplied experience was accepted as fact, not independently verified; no claim of competitiveness follows. |

Actual Read traces opened genres, review, doctoral-applications, academic-writing,
and evidence references, with no tool errors. They support reference-use claims;
they do not prove every instruction was followed. Raw unrelated initialization
settings and absolute personal paths were excluded from the record.

The pilot supports particular inference/dependency and scope behaviors while
leaving severity calibration unresolved. There was no post-pilot runtime tuning
or rerun presented as a causal improvement. The broader scenario sets remain
separate; this session does not execute them all or test actual reviewer agents.

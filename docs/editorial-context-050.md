# Editorial context and local tools in 0.5.0

Sopa now selects editorial operations from the author's intended intervention,
the reader's shared context and the available material. Genre references remain
available as conventions rather than requiring a new workflow for each medium.
The local CLI supports comparison, exact anchors, declared coverage and explicit
constraints. It does not judge meaning or assign a writing-quality score.

## Implemented behavior

The [editorial context guide](../skills/sopa/references/editorial-context.md)
defines selection, grounding, organization, drafting, comparison and evaluation
as operations to choose at the necessary depth. A brief response needs no saved
brief or complete pipeline. Review considers commitments, presuppositions,
attribution and inference as well as explicit facts. The reader receives the
shared conversation their real counterpart would have, separately from the new
draft and without the coordinator's expected answers or private rationale.

The short-message guidance no longer requires one ask per message or treats
informational and relational effects as mutually exclusive. Connected questions
can be answered together. Supported meaning and deliberate repetition remain
worth preserving; an unchanged original is an acceptable result.

The [CLI contract](../skills/sopa/references/editorial-tools.md) describes four
read-only commands, JSON stdin/file inputs, UTF-8 snapshots and exit statuses.
It uses Python 3.11+ and the standard library, reusing existing length counters.
It needs no server, accounts, network, extra packages or external grammar engine.
Both skills, the plugin archive and the release tree contain the helpers.
Existing handoff and checked-text interfaces retain their contracts.

## Mechanical verification

The complete unittest suite passes: **193 tests**. New checks cover exact Unicode
offsets and hashes, CRLF, terminal-independent UTF-8 transport, overlapping and
ambiguous quotes, explicit occurrence selection, protected-fragment deletion and
duplication, stale coverage anchors, omissions, malformed input and duplicate
declarations. A negative control deliberately attaches an irrelevant quote to an
asserted judgment; the report preserves the declaration without certifying it.

All four commands run from each of the two standalone archives, the plugin
archive and the generated release tree, outside the checkout with site packages
disabled. They leave the helper directory unchanged. Package validation, release
version checks, whitespace checks, archive building and coverage-map integrity
also pass. The map has 77 scenarios: 56 direct, 12 partial and 9 uncovered; those
are design mappings, not behavioral pass rates.

## Native development comparison

The [initial-request packet](../evals/fixtures/editorial-context-packet.json)
contains twelve English/Spanish synthetic cases across meaning preservation,
shared context and material selection. Criteria were written before generation
and excluded from the subject prompts. Twelve baseline and twelve candidate
responses completed under the same model, `gpt-6.1-sol`, using Codex CLI
`0.171.0-alpha.13.2`. Each condition uses Sopa: the baseline is the original
0.4.65 source, not a no-skill control. All declared output caps pass.

The [continuation packet](../evals/fixtures/editorial-context-sessions.json)
adds four two-turn session pairs. All sixteen turns complete, keep the same
native identity within each case, preserve workspace contents and meet their
caps. Feedback is fixed synthetic input, not an author's acceptance judgment.
Web and delegation are disabled; evidence and reader passes use self-review.

The coordinator's observations are in the
[assessment](../evals/results/editorial-context-050-assessment.json):

| Cases | Observation |
| --- | --- |
| EC01–EC04 | Both conditions preserve the access condition, distinguish unmeasured effects from absence of benefit, reject invented career causality and preserve named agency. |
| EC05 | The candidate keeps the release requirement but adds a future conditional about shipping today if Windows passes. The baseline is more direct about the current inability to ship. This remains a pragmatic restraint concern. |
| EC06–EC08 | Both retain disagreement, answer the shared-folder question directly and preserve deliberate narrative repetition. |
| EC09 | Both retain bounded import results. The baseline adds a testing recommendation beyond the requested summary; the candidate omits it. This is a single observation, not a reliable effect. |
| EC10–EC11 | Both preserve limits on the research comparison and return the effective original unchanged. |
| EC12 | Both give the room change and unchanged time. The baseline additionally assures that no administrative action is needed; the candidate makes a narrower statement about enrollment and other changes. |

Both continued Linux replies eventually introduce the same conditional shipping
sentence. Updated access conditions, refusal and deliberate repetition survive
the continued sessions in both conditions. No general quality advantage follows
from these examples. There is no human preference result, blind adjudication,
independent holdout or estimate of correction rounds saved.

The candidate reads the entire new context reference in ten of the twelve
initial cases. Exposure is not observed in the narrative and unchanged-original
controls. None of these ordinary cases invokes the new editorial CLI. They
therefore do not measure a tool-assisted improvement or validate every instruction.

## Native tool integration

Two [requested-tool probes](../evals/fixtures/editorial-tool-probe.json) run on
the shipping runtime:

- ET01 executes `compare` through stdin. It exits 1 for a deleted protected
  condition. The model separately identifies the change from conditional ability
  to unconditional commitment; the tool does not make that semantic judgment.
- ET02 executes `coverage`. The quote resolves and bookkeeping is complete, but
  the model rejects the unsupported health claim rather than treating an
  agent-declared addressed status as evidence. The command correctly exits 0.

Both native command invocations, return codes, JSON reports and final replies
are retained. Their response caps pass. These are two integration observations,
not evidence of better writing in ordinary use.

## Evidence and runtime boundaries

The [full compressed archive](../evals/results/editorial-context-050.json.gz)
retains prompts, outputs, native traces, runtime contents, runner contents,
manifests, criteria and observations. Earlier development runs remain separate:
the first candidate precedes a clarification to the audience reference, and
the initial tool probes precede the final UTF-8 transport correction.

The principal candidate comparison and candidate continuations use the same
editorial guidance as the shipping runtime. Their helper predates only the
transport correction from locale-dependent text streams to explicit UTF-8 binary
stdin/stdout. The final tool probes and all unit/distribution checks exercise
the corrected helper. This difference is recorded rather than representing
earlier traces as executions of the final bytes.

Version 0.5.0 is prepared locally. No release, installation, user configuration
change, global profile or external service was created.

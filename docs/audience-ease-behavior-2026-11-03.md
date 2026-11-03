# Audience adaptation and the limits of polish

3 November 2026 UTC. Sopa 0.4.15 unchanged. The
[fixture](../evals/fixtures/audience-ease-packet.json) and assessment plan were
committed before execution at `9194c643f9bd9965c908c1295fe1339d85de211b`.
The [run record](../evals/results/audience-ease-claude-2026-11-03.json) preserves
both exact prompts and outputs, setup, counts, model, and observed tool activity.
All service facts are invented; no private document or real result was used.

## Question and exposure

Does an edit respond to what its audience needs without treating more explanation
as automatically better? The same 22-word update went to two separate fresh
sessions. One audience understands service queues and percentile latency; the
other is a cooperative's board without that technical context. Each session
received the same factual brief and requested a natural, direct paragraph of
at most 85 words. Keeping an effective original was expressly permitted.

The supplied facts distinguish a before/after observation from a controlled
experiment, a measured percentile from an average or universal guarantee, and
request timing from unmeasured purchase outcomes. The assessment plan was not
sent to either session. Neither session saw the other audience or its response.

Claude Code 2.1.316 used its configured `claude-sonnet-5-5` model, restricted
read/skill tools, an empty MCP configuration, temporary working directories,
no session persistence, and a session-only local plugin. Both processes completed
in one turn, costing USD 0.0286722 and USD 0.0312442 respectively. No permanent
installation or host configuration changed.

## Registration did not establish skill execution

Both initialization events register Sopa 0.4.15 and advertise `sopa:sopa`. Both
prompts start with `/sopa:sopa`. However, neither event stream contains a `Skill`
invocation or a runtime-reference read. No returned reference exists to compare
against the pinned source. These facts establish availability, not that Sopa's
instructions or its mandatory reference routing were applied. No browsing,
delegation, file-writing, or other tool invocation was observed.

Do not count these outputs as verified Sopa-guided editorial successes. The
absence of tool calls also does not reveal every instruction internally supplied
by the host. Activation and reference use remain unverified for these requests;
the record does not infer a particular host or model cause.

## Observed wording and editorial assessment

| Audience | Output | Coordinator assessment |
| --- | --- | --- |
| Service engineers | 63 words; retained sharding, p95, milliseconds, numerical values, and unmeasured purchases. Added four-worker context and a causal qualification. | The supplied experimental limitation can matter, but the longer explanation and repeated business qualification have an uncertain benefit for this short update. Its broad wording about effects on orders is less precise than the specified purchase outcomes. More explanation is not evidence of easier reading. |
| Cooperative board | 70 words; explained the queue change and correctly converted 190/480 milliseconds to 0.19/0.48 seconds. Retained the uncontrolled comparison and lack of purchase/satisfaction evidence. | The phrase about 95 of every 100 requests omits measured-sample scope and can imply a continuing guarantee. An exact-count formulation also needs care for finite-sample quantiles. Workers remains unexplained for this audience. Avoiding jargon did not preserve every qualification or resolve every dependency. |

Both outputs are single paragraphs within the ceiling. Neither preserves the
original exactly. These mechanical facts are separate from judgments of voice,
scope, redundancy, and adequacy. The specialist edit's additional context is
supported; the concern is its value for this task, not fabricated content. The
board edit's possible guarantee reading is a semantic risk, not an observed
reader misunderstanding.

## Consequence for evaluation

Keep ease, correctness, context, interest, and meaning as separate questions.
The existing writing and audience guidance already makes those distinctions;
no runtime wording, package version, or blacklist changed after these outputs.
No retry was used to obtain a more attractive answer.

One output per audience cannot establish reliability, human preference, a causal
audience effect, or Sopa's contribution. There were no independent readers,
author-recognition judgments, reading-time measurements, or continuation results.
The [first-reader protocol](../evals/reader-session.md) remains a proposed way
to collect authorized feedback; it was not conducted here. The earlier
[whole-passage observation](whole-passage-ease-behavior-2026-11-03.md) also retains
its own semantic failures and does not become validated by this comparison.

The later [instrumentation follow-up](native-exposure-behavior-2026-11-03.md)
revisits AE01 to distinguish command parsing from full instruction exposure.
A direct invocation need not emit a `Skill` call; its earlier absence was not
proof of an activation failure. The explicit control exposes the full body,
but still reads no references. Neither observation establishes human benefit.

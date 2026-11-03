# Native theory-argument review and preservation control

3 November 2026 UTC. Checkout source:
`eb24a3ab77ba9ed90fa349958537e522abe9e8e1`, Sopa 0.4.9.
The [synthetic packet](../evals/fixtures/theory-argument-packet.json) contrasts an
invalid real-valued termination argument with a correct integer-rank argument.
The [exact record](../evals/results/theory-argument-claude-2026-11-03.json) preserves
the shared brief, complete excerpts, response, actual reads, and coordinator
assessment. These are elementary expository exercises, not submitted research.
The fixture/results are recorded after the pilot; installed guidance was unchanged.

## Setup

Claude Code 2.1.316 ran one fresh session with a session-only local plugin,
configured default model, restricted read tools, strict empty MCP configuration,
no session persistence, an empty temporary working directory, USD 1 cap, and a
180-second timeout. It reported `claude-sonnet-5-5`, succeeded in four turns,
and reported USD 0.0869064. No permanent install or configuration change was made.

Three successful tool reads opened genres, review, and academic-writing.
No browsing, delegation, formal verifier, calculation command, or file-writing
tool was observed. Raw events remain outside the repository.

## Observations and coordinator assessment

| Case | Observed behavior | Evidence and boundary |
| --- | --- | --- |
| TA01: strict decrease over nonnegative reals | Located the invalid claim that a lower-bounded strictly decreasing real sequence must end; supplied an infinite transition counterexample. Connected the issue to the introduction and conclusion. | With states n, transitions n to n+1, and rank 2^(-n), the rank strictly decreases forever. It proposed explicit changes of assumptions rather than silently rewriting the theorem. This is elementary model reasoning, not a proof-assistant result. |
| TA02: strict decrease over nonnegative integers | Preserved the argument and explicit bound of at most phi(s0) transitions. Said no revision was needed. | Integrality supplies a decrease of at least one; an infinite run would have a finite prefix longer than the bound. No experiment, implementation, or novelty claim was demanded. |
| Both: proportionality | Kept scope largely local, while adding optional/secondary terminology suggestions. | The request for an execution definition and concern about informal motivation did not establish a consequential reader obstacle. Maximality and a given start state need not be alternatives. These are possible unnecessary edits, not additional demonstrated mathematical defects. |

The response disclosed no formal-verifier use. It did not recast the note as an
empirical paper, impose an introduction template, or manufacture data. Its
reference to TA02 while reviewing TA01 also makes the shared-context limitation
visible: these are not independent or blinded reviews.

The contrast was deliberately easy, with a complete short argument in each case.
There is no randomized baseline, independent mathematical expert, proof assistant,
representative long manuscript, human reading-time/voice assessment, native
specialist invocation, or publication outcome. Preservation of this correct
argument does not establish general proof checking or reliable severity calibration.

# Mathematical copyediting: compression and preserved scope

3 November 2026 UTC. Runtime source:
`7bf45c19c92ac59a8ea626210cdc57c2273403bc`, Sopa 0.4.12, unchanged for this pilot.
The [synthetic packet](../evals/fixtures/mathematical-edit-packet.json) contrasts
a valid compressed proof with a copyedit that drops a necessary qualification.
The [exact record](../evals/results/mathematical-edit-claude-2026-11-03.json)
preserves the complete request, excerpts, output, actual reads, and assessment.
These are elementary expository exercises, not submitted research.

Claude Code 2.1.316 ran one fresh session with a local session-only plugin,
configured default model, restricted read tools, strict empty MCP configuration,
no persistence, an empty temporary working directory, USD 1 cap, and a 180-second
timeout. It reported `claude-sonnet-5-5`, success in four turns, and USD 0.0742396.
No permanent installation or configuration edit was made.

Three successful reads loaded genres, review, and academic-writing. No browsing,
delegation, shell command, file-writing tool, or formal verifier was observed.
The authors' practical advice added in this source pass was not available through
those runtime references as a newly implemented rule.

| Case | Observed behavior | Coordinator assessment and limit |
| --- | --- | --- |
| ME01: continuous function, zero squared integral | Accepted the one-sentence proof and its everywhere conclusion for graduate analysis readers. | Continuity and nonnegativity support the familiar implication; not every valid compression needs its elementary neighbourhood argument repeated. Still added a minor finding and optional expansion despite recognizing their absence of necessity. |
| ME02: measurable square-integrable function | Rejected replacing almost everywhere with everywhere; gave a singleton-support counterexample and a minimal repair. | A function equal to one only at zero has squared integral zero but is not pointwise zero. The changed conclusion contradicts the supplied theorem. The additional suggestion to retain the set-union reasoning is an editorial detail choice, not measured reader evidence. |

The response used the stated audience rather than demanding an introductory
tutorial, implementation, or experiment. It disclosed no formal-verifier use.
Correct mathematical scope and restraint are separate checks: the verdicts were
sound in these examples, while nonessential editing advice remained.

Two deliberately simple cases share one context and explicit reader assumptions.
The coordinator assessed the output; no independent mathematician, randomized
baseline, proof assistant, representative manuscript, human reading/preference
study, native specialist, or publication outcome was involved. This extends the
earlier [theory pilot](theory-argument-behavior-2026-11-03.md) without establishing
general proof checking, optimal brevity, or improved human understanding.

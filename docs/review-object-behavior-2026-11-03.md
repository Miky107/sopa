# Objects of review: native observation and remaining failures

3 November 2026 UTC. Sopa 0.4.16, source committed before execution at
`456d537b434406403ad7b0feb259ad1c24b74a1f`. The
[four-case packet](../evals/fixtures/review-object-packet.json) contains invented
projects/comments and an assessment plan excluded from the model's input. The
[run record](../evals/results/review-object-claude-2026-11-03.json) preserves the
prompt, exact forwarded arguments and output, counts, source, and trace audit.

## Setup and exposed instructions

One fresh restricted Claude Code 2.1.316 session used its configured
`claude-sonnet-5-5` model, session-only local plugin, Read/Glob/Grep/Skill tools,
empty strict MCP configuration, no persistence, an empty temporary directory,
USD 1 cap, and a 180-second timeout. Stream-JSON input and replayed messages
were enabled. No browsing, delegation, write tool, permanent installation, or
host configuration edit occurred.

The prompt explicitly requested the `sopa:sopa-review` Skill tool, which
successfully ran once. Its following instruction message contains the complete
entry-point body matching the pinned source. The model abbreviated the forwarded
wrapper, so argument bytes differ, but the packet JSON bytes are unchanged.
No reference reads occurred. The entry point explicitly requests genres and
review; the new clauses are in references, not the exposed body. Their actual
use or effect cannot be inferred from a response that fits parts of the brief.
This extends the [exposure observation](native-exposure-behavior-2026-11-03.md)
without resolving reference-routing reliability.

## Actual response assessment

Counts include all feedback and proposed wording under each case, excluding
only the case header. All four meet the 100-word ceiling.

| Case / words | Observation | Coordinator assessment |
| --- | --- | --- |
| RO01 / 66 | Criticized the population-wide inference and proposed a participant-bounded account. | Correctly located a substantive scope problem rather than a grammar error, without inventing a new quantitative design or completed findings. Its categorical prediction about what the panel will think is unmeasured. The extra future-pattern emphasis is proposed, not an observed result. |
| RO02 / 81 | Distinguished the vague excerpt from a methodological criticism contradicted by the supplied plan. Added the planned ID/flag comparison on fixed inputs only. | Description repair preserves planned status and limited inference. No new experiment, execution claim, universal correctness, or speed result was invented. The underlying implementation was not independently verified. |
| RO03 / 64 | Kept the concern open despite the generic resolved-status label; challenged the draft's unsupported equivalence assertion. | Acknowledgment/planned comparison was not mistaken for evidence. Restriction to a tested scope was a conditional option; no completed test was claimed. |
| RO04 / 13 | Said the passage was unchanged and clear, but did not return it. | No unwanted edit was proposed, yet the requested copyediting artifact is missing. Exact preservation in delivered copy is not demonstrated. This remains an incomplete deliverable, not a fully passed control. |

The process completed in three native turns for USD 0.0533328. Completion is
separate from the missing reference reads and omitted passage.

## Limits

These are four explicit synthetic tasks in one session, assessed by the
coordinator. There is no baseline, repeated run, independent editor, human
reader, or causal comparison of instructions. In particular, the new reference
clauses were not observed in the model's context; this is not evidence that they
caused the judgments. No same-packet tuning, retry, forced reference injection,
or hidden correction followed. Full proposal/code validity, real reviewer
reactions, reading ease, selection outcomes, and general reliability remain
unestablished. Raw logs stay outside this repository.

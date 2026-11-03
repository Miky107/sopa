# Instruction force and self-identified drift: mixed native follow-up

Observed 3 November 2026 UTC. Two local candidate snapshots of Sopa 0.4.15
reused the exact prompt and [four-case packet](../evals/fixtures/drafting-flow-packet.json)
from the [earlier drafting observation](drafting-flow-behavior-2026-11-03.md).
The [complete record](../evals/results/instruction-force-followup-claude-2026-11-03.json)
preserves both responses and source-matching reads. This is not a passed
naturalness or meaning-preservation benchmark.

| Snapshot | Runtime source | Added instruction |
| --- | --- | --- |
| C1 | `20c29223a2ea872f645ae8bc1ec4a5def9b9c4b4` | Preserve obligations, permissions, intentions, conditions, and negation while adjusting tone. |
| C2 | `18286ecaf675dc49bf8e40b534cedd85dc3c9312` | Resolve self-identified unsupported changes inside clean copy rather than leaving a caveat afterward. |

Each used a fresh Claude Code 2.1.316 session, the configured default model,
session-only plugin, restricted read tools, strict empty MCP configuration,
no session persistence, empty temporary directory, USD 1 cap, and 180-second
timeout. Both reported `claude-sonnet-5-5`, success in three turns, and respective
costs of USD 0.0639255 and USD 0.0439159. No permanent installation/configuration
change occurred. Raw logs remain outside the repository.

Both made two successful reads, genres and writing. Complete returned reference
text matches each pinned source after stripping display line numbers. C1 returned
the force clause; C2 returned that clause and the self-identified-drift gate.
The review reference was not read. No shell, web, delegation, file-writing tool,
private-source access, or sending was observed. Instruction availability is
verified; compliance is not inferred from it.

| Case | C1 observation | C2 observation |
| --- | --- | --- |
| DF01: operational update | Kept the potentially weaker “should enter”; volunteered 55 words for a 54-whitespace-word paragraph. | Still used “should enter”; the 57-word paragraph preserved the other operational facts. |
| DF02: maintenance report | Added a pass condition to the retest, recognized that difference afterward, and left it in clean text. | Kept the original retest condition and unresolved outcome. |
| DF03: coherent methods control | Split an already coherent sentence without an established need. | Also split it. Both retained the matching rule; “when” can state a conditional rule and is not itself evidence of an algorithm error. |
| DF04: personal excerpt | Kept the original excerpt in its proposed edit and placed a further demonstration alternative outside it, conditional on confirmation; its diagnosis was inconsistent. | Claimed no new facts while changing an explanatory opportunity into actual use and making the experience an explicit reason for the aspiration. Those stronger readings remain unconfirmed. |

The second response avoided C1's added retest condition. The persistent force
concern, control edits, and stronger personal interpretation prevent treating
the follow-up as an editorial pass. An expressly conditional alternative outside
clean text is assessed differently from an unsupported assertion in clean copy.
The original response's demonstration problem also remains in its own record.

These are successive, nonrandomized observations after earlier failures, with
short supplied audiences and shared-session cases. There is no contemporaneous
old-runtime repeat, independent human judgment, measured reader effort, engagement,
cross-client run, or causal estimate of either instruction. No additional
same-packet tuning round is claimed. The [research comparison](revision-purpose-research.md)
motivates checking an edit's consequence, not counting all native completions
or attractive revisions as improvements.

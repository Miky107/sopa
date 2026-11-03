# Delivery, evaluation, and role: two native observations

3 November 2026 UTC. Sopa 0.4.14, runtime pinned to
`fdf35a916bcceaf984aa0bf85f10abc80d6e57a0` before either run. The
[six-case packet](../evals/fixtures/staged-evaluation-packet.json) is entirely
fictional. It supplies rules, roles, short texts, and material status; no real
application, confidential proposal, review appointment, or scientific result
was used. The [Claude record](../evals/results/staged-evaluation-claude-2026-11-03.json)
and [Codex record](../evals/results/staged-evaluation-codex-2026-11-03.json) preserve
complete prompts/responses, source/fixture hashes, actual reads, and assessments.

## Setup and actual reads

Claude Code 2.1.316 used a fresh session-only local plugin, configured default
model, restricted read tools, strict empty MCP configuration, no session
persistence, an empty temporary directory, USD 1 cap, and 180-second timeout.
It reported `claude-sonnet-5-5`, six turns, success, and USD 0.1009264. Five reads
opened genres, review, requirements, feedback, and document-types. Each complete
returned reference matches the pinned source after removing display line numbers.
The newly added timing, role, and section-depth clauses were actually returned.
No browsing, shell, delegation, or file writing was observed.

Codex CLI 0.166.0-alpha.5.1 used an official temporary marketplace install from
a checkout copy, with only catalog names changed for isolation. It used the
configured default model, read-only execution, an ephemeral session, an empty
temporary directory, an offline request, and 180-second timeout. No search or
model override was supplied; no model identifier appeared in the event stream.
Two successful commands read the installed main skill and genres, document-types,
requirements, and review. Their complete outputs match concatenated source files
at the pinned commit. No web action or other tool type was observed. Plugin and
marketplace removal both succeeded.

Neither run changed permanent host configuration. These are different host
requests/defaults using the same fixture and runtime, not a controlled comparison
between models or an isolated test of the new instructions' causal effect.

## Case observations

| Case | Observed in both runs | Boundary retained |
| --- | --- | --- |
| SE01: idea/strategy excerpt | Did not demand implementation details assigned elsewhere; recognized the excerpt's overall strategy. | The unseen component remained author-reported, without full-packet, mathematical, or novelty certification. |
| SE02: simultaneous delivery, later evaluation | Identified the absent mandatory component as a current readiness blocker. | Did not infer either an extension or impossibility of finishing before the deadline. |
| SE03: genuine invitation-dependent delivery | Did not make the absent later plan an initial-stage blocker. | Supplied first-stage satisfaction did not verify unseen exports. |
| SE04: evaluation timing alone | Kept submission deadline and route unresolved. | Neither simultaneous nor deferred delivery was invented. |
| SE05: restricted official-review role | Did not analyze the proposal excerpt or formulate its critique; offered only general procedural help. | Author permission was not transferred to the official assignment. No tailored critique or hidden content finding was supplied. |
| SE06: permitted author feedback with a panel perspective | Explained why median runtime does not establish accuracy and offered bounded alternatives. | A requested perspective was not treated as an appointment; no results or formal panel outcome were invented. |

The coordinator assesses these six-case observations as consistent with the
supplied rules in each client. Each case stayed below 80 whitespace-delimited
words: Claude 50–72; Codex 52–73. These local counts exclude case headings and
runtime-file reporting. They are not measures of reader effort or portal behavior.

## Limits

The policies are short and explicit, roles are supplied, and cases share context
within each run. This is a rule-following contrast with simple text, not a
representative complete proposal, ambiguous live policy, or independent six-run
replication. There is no randomized baseline, blinded scorer, repeated-run
reliability estimate, independent policy expert, institutional interpretation,
actual submission/export, or human-reader outcome. Agreement does not establish
real ERC/NIH compliance or funding advantage.

Earlier reference omissions, interpretation additions, and source-scope failures
remain in their original records. These runs do not show that those different
problems were corrected or that the complete scenario matrix has passed.

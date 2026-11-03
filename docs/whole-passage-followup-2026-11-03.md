# Factual clarification follow-up: two candidate snapshots

3 November 2026 UTC. The [earlier 0.4.10 observation](whole-passage-ease-behavior-2026-11-03.md)
found a disputed causal interpretation added while cutting repeated lessons.
This follow-up reuses the exact [three-case packet](../evals/fixtures/whole-passage-ease-packet.json)
and normalized prompt. The [full record](../evals/results/whole-passage-followup-claude-2026-11-03.json)
keeps both responses, exact runtime commits, reads, clause visibility, and limits.
Both candidate snapshots use version 0.4.11, developed before its first push.

| Snapshot | Runtime commit | Specific change | Observed WP02 behavior |
| --- | --- | --- | --- |
| C1 | `4fc4ca5cbeaa70a8c26e14104a60594c6dee1d17` | Newly explicit causes, motives, and procedural details need support. | Still attributed low response to survey burden as the team's interpretation. The generic rule did not resolve this concern. |
| C2 | `81ab4ddd7a4f1df1e225a96b11dd265b56d1cf3a` | A stated lesson does not identify an outcome's cause; attributed explanations also need support. | Explicitly left the cause unknown and retained a lesson without the added burden explanation. |

Claude Code 2.1.316 used one fresh session per snapshot, the session-only local
plugin, configured default model, restricted read tools, strict empty MCP
configuration, no session persistence, empty temporary working directories, and
a USD 1 cap/180-second timeout each. Both reported `claude-sonnet-5-5`, success
in four turns, and respective costs of USD 0.0718203 and USD 0.0696565.
No permanent installation or configuration edit was made.

Each run made three successful reads: genres, review, and writing. Captured tool
results contain the generic clause in both runs and the lesson/attribution clause
only in C2. This verifies that the tested instruction was available; it does not
prove that it caused the observed change. No browsing, delegation, shell, or
file-writing tool was observed.

Both preserved the direct original in WP01 and proposed no technical line edit
in WP03. Both also overstated evidence of human effort or audience preference.
C2's diagnosis of agency loss is imprecise: the allegedly problematic identification
phrase still has an active author. Its shortened lesson can also imply a conduct
change more strongly than the original reflection on importance. That remaining
meaning/voice concern is retained, rather than certifying that nothing was added.

These are successive, non-randomized model observations after seeing preceding
failures. Shared cases, explicit preservation instructions, stochastic variation,
and coordinator assessment limit interpretation. There is no blinded comparison,
independent human preference/reading-time study, expert consensus, or established
causal instruction effect. The original and C1 concerns remain in the record.
The source-based multiple-limit/page-unit scenarios added in the same release
were not exercised by these writing requests.

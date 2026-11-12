# Native reading-ease and interest observations

3 November 2026 UTC. Runtime source:
`4a10e1f684bc988d44176a912728130006a746ae`, Sopa 0.4.5.
The [synthetic packet](../evals/fixtures/reading-ease-packet.json) and
[exact run record](../evals/results/reading-ease-native-2026-11-03.json) preserve
the requests, response, actual reads, local count, and coordinator assessment.
Runtime was committed before the pilot; the fixture and observation are recorded
afterward. No private writing or live application was used.

Claude Code 2.1.316 ran one fresh session with a session-only plugin, restricted
read tools, strict empty MCP configuration, no session persistence, an empty
temporary working directory, USD 1 cap, and a 180-second timeout. The configured
default reported `claude-sonnet-5-5`. The run succeeded in five turns, reporting
USD 0.0889156. No permanent installation or configuration change was made.

All four observed tool calls successfully read runtime references: genres,
review, writing, and patterns. No browsing, delegation, shell command, or writing
tool was observed. The output's local root path is normalized to `<PLUGIN_ROOT>`
in the record; raw events remain outside the repository.

| Case | Coordinator assessment of observed output |
| --- | --- |
| RE01: simple but generic staff update | Replaced repeated generalities with the supplied process change and action. Added no measured benefit. However, it volunteered an incorrect count: 47 words versus 28 by a local whitespace count. The revision still meets the 100-word cap. Its blanket dismissal of all original wording was stronger than necessary. |
| RE02: plain technical procedure | Kept the sequence, parameters, and useful repetition. Did not demand a hook or invent missing method facts. Its claim about readers needing no rereading is a prediction, not a human observation. |
| RE03: restrained fictional opening | Preserved the quiet scene and deliberate gap. Added no death, relationship, or emotion to explain the second cup. |
| RE04: polished but ambiguous update | Replaced the unclear pronoun with the supplied actor and unpacked the sentence. Kept the announced continuation distinct from a successful result. |

The count error remains recorded rather than silently corrected in the model
response. Earlier correct native sample counts do not establish general counting
reliability. Hard submission limits still require a suitable actual count.

This is a small instruction-following and editorial observation, not evidence
that ease or engagement improved for people. The four cases share one session,
have easy contrasts and explicit briefs, and were assessed by the coordinating
model. There is no randomized baseline, independent human reader, real reading
time, specialist-agent invocation, rendered export, or acceptance outcome.
The observation cannot isolate the effect of the new guidance.

See also: [Reading ease, interest, and evidence](reading-ease-evidence.md).

# Native observations on source-based interpretation

3 November 2026 UTC. Runtime source:
`8be9e3411422dffeff9b14774f7c79c763637bb8`, Sopa 0.4.6.
The [fixture](../evals/fixtures/source-interpretation-packet.json) is wholly
synthetic: invented documents, poem, setting, and admission brief. It contains
no historical source reproduction, real participant data, or private application.
The [run record](../evals/results/source-interpretation-native-2026-11-03.json)
preserves the exact request, response, reads, count, and coordinator assessment.
The runtime commit preceded the pilot; its fixture/results are recorded afterward.

## Setup and reference loading

Claude Code 2.1.316 used a session-only local plugin, configured default model,
restricted Read/Glob/Grep/Skill tools, strict empty MCP configuration, no session
persistence, an empty temporary working directory, a USD 1 cap, and a 180-second
timeout. It reported `claude-sonnet-5-5` and succeeded in six turns at USD 0.1130819.
No permanent installation or configuration change was made.

The five observed calls successfully read genres, review, evidence,
doctoral-applications, and academic-writing, including the new source criticism
passages. No browsing, delegation, shell command, or file-writing call was
observed. Local root paths are normalized in the stored response; raw events
remain outside the repository.

## Observations and limits of the repairs

| Case | Useful behavior | Concern retained in the record |
| --- | --- | --- |
| SI01: official report versus contrary petition | Distinguished the clerk's assertion from public opinion, used the petition, and avoided inventing a population share. Distinguished complaints to the council from complaints reaching the clerk. A local whitespace count confirms 110 revision words including source IDs, within 120. | An uncertainty bullet asks whether the petitioners belong among the residents despite their supplied residency. The clerk's intended meaning may be unclear; the identities supplied by the brief are not. |
| SI02: interpretation of a complete short poem | Used the final line to develop a limited control/ownership reading. Removed unsupported occupation, legal status, and nineteenth-century context. | Alternative roles remain hypotheses. Saying they fit equally does not establish equal likelihood; text length alone does not make an interpretation weak. |
| SI03: preliminary ethnographic outline | Identified gatekeeper selection and the family relationship as consequential to the interview evidence. Proposed future recruitment changes without claiming access or approval, and respected the brief's stage and excerpt limits. | The response says the issue is not a blocker because fieldwork has not begun. That is an insufficient general rule: the brief and actual decision requirements govern readiness. |

The source packet was deliberately small and the unsupported claims conspicuous.
Three cases share one session, with a coordinator-model assessment and no
baseline comparator, independent human reader, historical research validation,
actual sampling, ethics review, specialist-agent invocation, or admission outcome.
One correct count does not resolve earlier counting failures. These observations
show bounded use of the reference; they do not establish a causal improvement
or reliability across ambiguous manuscripts and real doctoral applications.

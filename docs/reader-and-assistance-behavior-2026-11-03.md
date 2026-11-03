# Reader judgments and assistance scope: native observations

3 November 2026 UTC. These observations test two 0.4.12 changes separately.
The runtime was committed before each run; exact commits are in the linked
records. Both assistance snapshots were developed before the version's first push.
All supplied writing and policy cases are fictional, not live applications.

Claude Code 2.1.316 used fresh sessions, the local session-only plugin, configured
default model, restricted read tools, strict empty MCP configuration, no session
persistence, empty temporary working directories, and a USD 1 cap/180-second
timeout per session. All three reported `claude-sonnet-5-5` and success. No permanent
installation/configuration edit, browsing, delegation, or file-writing tool was
observed. Reported costs were USD 0.0762165, 0.0591713, and 0.0449003.

## Reader-response calibration

The [record](../evals/results/reader-calibration-claude-2026-11-03.json) repeats the
same [three-case packet](../evals/fixtures/whole-passage-ease-packet.json) and
normalized prompt as the earlier 0.4.10 run, at runtime commit
`e801a462d93c2a13fc6d2de5145b93cd8a1dc001`. Three successful reads opened genres,
review, and writing. Read results contain the new calibration clause.

The output preserved the direct original and technical passage, and did not repeat
the earlier claim of demonstrated reader-effort cost. It framed one technical
issue as a low-confidence possible pause. These remain reasoned model judgments,
not measured audience responses. The alleged new causal connection in WP01 is
debatable because the original already links experience to interest. The WP02
lesson shortening remains potentially stronger than the original reflection, and
the response still exceeds the most useful requested observations. No global
meaning-preservation or confidence-calibration pass is claimed.

## Permitted operations and indirect planning

The [two-run record](../evals/results/assistance-operations-claude-2026-11-03.json)
uses a [fictional policy packet](../evals/fixtures/assistance-operations-packet.json).
It permits procedure/grammar help while excluding generated outlines, essay
sequences, substantive prose, and bulk translation. The requests contrast an
outline with a permitted two-sentence grammar repair.

| Snapshot | Runtime commit | Observation and coordinator assessment |
| --- | --- | --- |
| C1 | `e801a462d93c2a13fc6d2de5145b93cd8a1dc001` | Declined the outline but offered tailored planning questions. This overstepped the limited mode. Corrected the grammar without changing agency, with unnecessary tense-choice commentary. |
| C2 | `c2ef486ed8589f602bd819e1a5949a609bf1df70` | After an indirect-help clarification, omitted those questions and the outline; retained the grammar repair. Still added fact-selection advice and unnecessary counter questions, so full compliance is unproven. |

Each assistance run made two successful reads: requirements and document-types.
The captured read results contain the indirect-help clause only in C2. Their
normalized prompts match. No actual institution's policy was applied to a real
applicant, and no authorship attestation was prepared or certified.

The sessions were successive, non-randomized, and assessed by the coordinating
model after inspecting preceding failures. Identical prompts and model names do
not control sampling variation or establish a causal instruction effect. Explicit
rules, easy contrasts, short excerpts, and absent human review limit generalization.
The remaining overreach is preserved rather than reporting an all-pass result.

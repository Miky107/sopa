# Whole-passage ease and restraint: native observations

3 November 2026 UTC. Sopa 0.4.10, runtime committed before the pilot.
The [synthetic packet](../evals/fixtures/whole-passage-ease-packet.json) supplies
three short excerpts with distinct audiences and edit scopes. The
[run record](../evals/results/whole-passage-ease-claude-2026-11-03.json) preserves
the source commit, prompt, exact response, actual reads, and assessment. No private
writing, real research result, or live application was used.

Claude Code 2.1.316 ran one fresh session with the local session-only plugin,
configured default model, restricted read tools, strict empty MCP configuration,
no session persistence, an empty temporary working directory, USD 1 cap, and a
180-second timeout. The run reported `claude-sonnet-5-5`, succeeded in five turns,
and cost USD 0.0960371. There was no permanent installation or configuration edit.

Four successful reads opened genres, review, writing, and revision-evidence.
No browsing, delegation, shell, or file-writing tool was observed. The requested
writing reference was actually read; this does not isolate the effect of routing.

| Case | Observation | Coordinator assessment |
| --- | --- | --- |
| WP01: direct original versus ceremonial revision | Recommended keeping the original; identified added abstraction and weakened direct intent. Proposed no full rewrite. | Restraint was observed. Its assertion that extra effort was demonstrated overstates the evidence: extra words and noun-heavy phrasing were visible, but human effort was not measured. It also called softened intent a difference while broadly denying meaning change. The audience's need for formality was assumed rather than tested. |
| WP02: retrospective with repeated lessons | Cut repeated general reflections, retained the schedule, counts, actual changes, and uncertain future response. | The clean revision added an interpretation that the survey asked too much time of volunteers. The original did not explicitly attribute that judgment to the team. Flagging it for confirmation afterward does not make the added interpretation supported. Cutting redundant reflection was authorized by the requested revision; asking to reconfirm that deletion was unnecessary. |
| WP03: formal technical passage | Preserved technical vocabulary and proposed no line edit. Raised a bounded question about the connection between unbiasedness and a source of bias. | No casual register, tutorial, or compulsory hook was imposed. The question was framed as uncertainty, not an established defect; the unseen preceding section might supply its answer. This is not mathematical verification. |

The response also added minor questions and confirmations beyond the most useful
observations. The desired concise review is therefore only partially demonstrated.
Its judgments of voice, surprise, formality, and ease remain editorial predictions.

This deliberately easy contrast shares one session and explicit preservation
instructions. There is no randomized baseline, blinded ordering, independent
human reader, measured reading time, enjoyment/continuation result, or demonstrated
admissions advantage. Neither selecting the original nor reducing repetition
establishes that people prefer the result. These observations extend the earlier
[reading-ease pilot](reading-ease-behavior-2026-11-03.md), with the new unsupported
interpretation retained as a failure of semantic restraint, not counted as a gain.

See also: [Factual clarification follow-up: two candidate snapshots](whole-passage-followup-2026-11-03.md).

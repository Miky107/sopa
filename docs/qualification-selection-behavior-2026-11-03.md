# Necessary qualifications and deliberate fictional formality

3 November 2026 UTC. Existing Sopa 0.4.25 and the
[fresh packet](../evals/fixtures/qualification-selection-packet.json) were pinned
at `63903b231eae2bce404d43b2541c16559cfe8a1d`. The
[record](../evals/results/qualification-selection-native-2026-11-03.json) retains
prompts, full outputs, source hashes, counts, exposure, and coordinator judgments.
The [literary source review](literary-revision-evidence.md) motivated a contextual
preservation control; none of those authors' prose was supplied for imitation.

## Setup and exposure

One fresh `sopa-review` session per client handled the same three independent
fictional requests. Source research, previous outputs, and the evaluation plan
were excluded. There was no model override, same-packet retry, outcome-based
fixture tuning, or subsequent runtime revision. All tasks were offline/read-only
and limited to supplied facts and runtime instructions.

| Client | Setup | Observed exposure |
| --- | --- | --- |
| Claude Code 2.1.316, `claude-sonnet-5-5` | Session-only plugin, explicit Skill call, restricted Read/Glob/Grep/Skill, strict empty MCP configuration, no persistence, temporary directory, USD 1 cap, 180-second timeout | Full review entry-point expansion matches pinned source; the forwarded task and packet bytes match. Two completed Read outputs match the full writing and review references, including the 0.4.25 qualification guidance. |
| Codex CLI 0.166.0-alpha.5.1, configured default, exact model identifier unexposed | Both skills installed temporarily at 0.4.25 from a pinned archive under a unique marketplace name; read-only ephemeral execution outside the checkout, 180-second timeout | Six completed reads match source bytes: the review entry point and genres, document types, review, evidence, and writing. |

No browsing, delegation, or file-writing tool occurs in the task traces. Codex's
case directory is empty. Temporary plugin/marketplace removal succeeds; a filtered
plugin listing is empty and the marketplace is absent. Neither client invokes a
counter. Claude's restricted tools contain no executable counter; this is not a
test of unrestricted local counting capabilities.

## Returned work

### QS01: keep the boundary relevant to the decision

Both revisions retain 48 students, the 4.4/5 usefulness rating, and its status as
perceived usefulness. Both retain the lack of a performance test/comparison and
do not infer improved performance or no effect. Both remove file-saving and
annual-report status from the panel-facing paragraph. The distinction matters
for this specified performance-evidence task, not because every summary must
repeat every unmeasured outcome.

### QS02: remove internal status without inventing readiness

Both retain the prospective sensor-placement question and connect sampling and
measurement training with interpretation of readings. Neither invents previous
research, collected data, an appointment, a budget, or a finding. Both remove
the lab, budget, data, and unconfirmed-supervisor absence sentences.

Claude adds an aspiration to build grounding before choosing a supervisor after
year one. The program sequence is supplied, but that extra personal sequencing
preference is a proposed elaboration for author review, not a verified new
biographical fact. Its usefulness is unmeasured. Codex keeps only the question
and training relationship in the passage.

The separate editorial note has 36 whitespace-separated words in Claude's output
against a 35-word maximum; Codex has 23. The label is excluded, and neither
paragraph is capped. Claude's overrun is retained despite correct substantive
selection and actual exposure to the delivery instructions.

### QS03: preserve formality that has a purpose

Both return the original words and face-down-envelope action. Codex changes
straight to curly quotation marks. The uncontracted speech, restraint, and unknown
contents/motive remain. The exact-wording match is an observed preservation
choice, not a universal criterion or proof of human preference. The brief is
explicit; it does not test reconstructing an author's unstated intention.

## Limits

Both processes exit normally. Claude completes in five turns at USD 0.0901438.
This supports a bounded observation of qualification selection and deliberate
voice under explicit briefs. It is not a causal comparison with 0.4.24, a success
rate, human ease/interest study, real-author voice assessment, or completed
scenario matrix. The explicit rule and facts make these cases easier than many
real documents. Main `sopa`, exports, long drafts, real policies, admission
outcomes, and ChatGPT web were not tested here. The earlier native export timeout
and other failures remain separate; this result does not resolve them.

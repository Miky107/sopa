# Native client behavior check

3 November 2026 (UTC). These are observed model-backed client runs, separate
from the earlier installer-only and collaboration-session checks.

Inputs, responses, relevant initialization metadata, and reference-read traces:
[native observations](../evals/results/native-clients-2026-11-03.json).
The Claude candidate used the exact
[calibration patch](../evals/fixtures/native-review-calibration.patch) against
commit `c7f8f9ccea8bdad16f449625af0ae4b4a990283c` (Sopa 0.3.2).
No real application material was used.

## What ran

| Client / setup | Observed activation and result | Limits |
| --- | --- | --- |
| Codex CLI 0.166.0-alpha.5.1; temporary repository marketplace, fresh ephemeral `exec`, read-only command permissions | Installed 0.3.2, invoked `$sopa`, read the skill and four references from its installed cache, and returned an 87-word proposal summary. Access uncertainty, fallback, and planned status remained explicit. Plugin and marketplace entries were removed afterward. | Configured default model; exact model identifier not exposed in captured events. A local source tests packaging/activation, not every user's GitHub access. One writing task, not all profiles. |
| Claude Code 2.1.316; session-local plugin, `/sopa:sopa-review`, restricted tools, empty strict MCP configuration, no session persistence | Native initialization exposed both Sopa commands and version 0.3.2; the reviewer read five relevant references and returned a critique without rewriting. Reported model: `claude-sonnet-5-5`. | One synthetic professional-degree paragraph, not a full application. Source loaded locally rather than by another marketplace reinstall. |
| Claude Code, fresh session with the same input and calibration patch | Read the same five references. It classified the process-note leak as minor and additional scale/design detail as optional suggestions. | One before/after observation, not randomized or repeated sampling. Candidate metadata remained 0.3.2 while its instructions were modified; it was not published under that version. |

Both clients' captured tool traces show the relevant reference reads; this is
stronger evidence of activation than a final response merely claiming to use a
skill. No native specialist-agent execution or live requirements research was tested.

## Review calibration finding

The baseline Claude review correctly preserved the causal caveat, recognized
optional faculty names, and identified a verification note inside the prose.
It also labeled missing scale and a more explicit practicum plan as major
weaknesses, even though the paragraph already supplied the requested background,
learning goal, and intended practice. Whether extra detail improves this statement
is an editorial judgment; its absence did not establish a major defect from the
supplied brief. The same review called the annotation both minor and a likely
blocker, leaving severity unclear.

The targeted patch asks reviewers to distinguish absence from demonstrated harm,
an excerpt from a whole document, and supplied context from independent verification.
It preserves critical feedback when a consequence is supported. The candidate
response still found a real annotation issue while treating possible additions
as choices. A coordinator model assessed this result; no applicant or blinded
human reader has confirmed its usefulness, voice, or severity judgments.

## Scope of the evidence

The Claude requests were separately capped at USD 1 by the client; reported costs
were about USD 0.085 and USD 0.082. These are recorded run outputs, not a current
pricing recommendation. No persistent personal plugin install or configuration
override was retained. Native run metadata in this repository omits unrelated
client initialization details and normalizes local paths.

The runs demonstrate these invocation paths and bounded observed outputs. They
do not establish cross-client equivalence, general editorial reliability,
admissions benefit, proof correctness, rendered-export quality, or complete
behavioral coverage. The broader scenario matrices remain separate work.

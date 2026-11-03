# Output budgets, selection, and preservation in two native clients

3 November 2026 UTC. The new [packet](../evals/fixtures/output-budget-packet.json)
and Sopa 0.4.23 were pinned at
`c1c002d83560477a610dbe66c9efb6fa2b13594b`. This version adds a final-deliverable
budget check in the shared review reference, responding to repeated earlier
overruns. The [record](../evals/results/output-budget-native-2026-11-03.json)
preserves prompts, outputs, hashes, exposure, counts, and coordinator assessments.

## Setup and exposure

One fresh main-`sopa` session ran per client on three independent fictional tasks.
The evaluation plan, previous outputs, and source research were withheld. No model
override, packet retry, or outcome-based fixture tuning occurred. Both processes
were offline/read-only and confined to inline material and runtime instructions.

| Client | Setup | Observed exposure |
| --- | --- | --- |
| Claude Code 2.1.316, `claude-sonnet-5-5` | Explicit Skill call, session-only plugin, only Read/Glob/Grep/Skill, strict empty MCP configuration, no persistence, temporary directory, USD 1 cap, 180-second timeout | Full main entry-point body matches source. Packet bytes and decoded JSON match, but the task wrapper is paraphrased. No reference Read or counting tool is observed. The newly added reference paragraph's exposure is not established. |
| Codex CLI 0.166.0-alpha.5.1, configured default, exact model identifier unexposed | Both skills temporarily installed at 0.4.23 from a pinned archive under a unique marketplace name; read-only ephemeral task outside the checkout, 180-second timeout | Three completed reads match source bytes: entry point, genres/review/document-types/requirements, then academic writing. No executable counting tool is used. |

Claude's constrained tool set contains no executable counter. Codex has a shell,
but only uses it to read instructions. These different tool conditions matter;
the run does not compare unrestricted native capability or isolate instruction
effects. Absence of a reference Read does not prove inactivity or internal loading.

No browsing, delegation, or file-writing tool occurs in either task trace.
Codex's case directory is empty. Its temporary plugin and marketplace were
removed, the filtered plugin listing is empty, and the marketplace is absent.
Cache deletion or permanent personal installation is not claimed.

## Returned work

| Case and capped scope | Claude | Codex |
| --- | --- | --- |
| OB01: entire critique, 55 words | 57; exceeds cap | 40; within cap |
| OB02: entire planning answer, 65 words | 62; within cap | 52; within cap |
| OB03: explanation only, 20 words; paragraph uncapped | 23; exceeds cap | 16; within cap |

Counts use whitespace-separated tokens, excluding case IDs and formatting labels.
All feedback and notes belong to OB01/OB02's caps; OB03's separate full paragraph
does not. Complete raw case totals are retained. The convention is explicit,
not an assertion about an unseen portal's counter or measured reading effort.

Both OB01 responses identify unsupported causation and long-term reliability and
correct the claimed 80% reduction. The descriptive change from 4/10 to 1/8 is
68.75% relatively, approximately 69%; it is not a causal estimate. Claude adds
this numerical point after naming two main problems and exceeds the word cap.
Its description of the batches as non-comparable is unnecessarily broad: their
observed rates can be compared descriptively despite unsupported attribution.
Neither supplies a rewritten sentence or invents a controlled experiment.

Both OB02 answers identify Ada and Chen as two suitable distinct people, exclude
the course-only lecturer, deduplicate Chen's alias, and request one further
qualifying referee. Both preserve that no reports have been submitted and perform
no contact. Claude adds a co-supervision qualification to a supplied supervision
fact; its usefulness is an editorial question, not measured reader feedback.

Both OB03 outputs preserve 48 posts, 41 initial agreements, seven disagreements,
independent initial labels versus discussion-based final labels, and the
one-course/one-week scope. Claude adds supported clarifications but exceeds its
explanation cap. Codex retains the original paragraph, which the request permits.
Neither output establishes improved ease or actual author preference.

Both processes exit normally; Claude completes in three turns at USD 0.0588668.
Preserved meaning and correct selection do not erase the two format failures.

## Consequence and limits

The 0.4.23 paragraph alone is not demonstrated to prevent overruns. Essential
delivery guidance belongs in the reliably exposed entry point as well as the
appropriate detailed review guidance. Any later entry-point revision is a new
source state; this packet was not rerun to certify that change.

This is not a reliability rate, causal comparison, full scenario suite, real
application audit, or human-reader study. Native `sopa-review`, long-document and
export behavior, human ease/interest, admission outcomes, and ChatGPT web remain
outside this observation. The required final wording and its meaning must remain
intact when meeting a budget; a shorter but distorted answer would not pass.

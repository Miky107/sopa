# Trajectory review and revision diagnostics

Three private writing-use chats and selected author interventions in a development
chat exposed recurring trouble with narrative direction, opening selection and
the scope of a proposed research poster. Private transcripts, quotations, source
locators and the detailed retrospective remain outside this repository. The
public [diagnostic packet](../evals/fixtures/trajectory-repair-packet.json) changes
domains, people, events and wording while preserving the decisions under test.

## What the retrospective supports

- Evidence fidelity, comprehensibility and a persuasive reason to consider an
  applicant are different judgments. An earlier revision removed a supported
  decision episode, and a later author objection caused it to be recovered.
- Making prose simpler can leave its organizing choice unresolved. Concentrating
  on one reproducible example can also reduce a whole application to a small
  implementation detail. A poster's contribution and its running example need
  separate consideration.
- An immediate application prompt and a longer-term research direction need
  compatible roles. The most recently inspected project does not automatically
  supply either role.
- A recommendation for present participation needs present-status evidence;
  checking someone's older scholarship is insufficient for that action.
- New author facts, a newly expressed preference, optional presentation
  improvements and an intentionally unsent draft are not automatically failures.

The chats span multiple runtime versions. The newest application was active at
inspection, with no final author acceptance. The retrospective supplies failure
examples, not a failure rate, a count of avoidable rounds, or a comparison of
runtime versions. Several general safeguards were already present; duplicating
them would not demonstrate a repair.

## Local instruction changes

The main entrypoint now routes rejected drafts to feedback guidance and research
posters to academic-writing guidance. The corresponding references distinguish
document jobs in a motivation-and-poster packet, recover accepted constraints
after repeated rejection, keep a running example subordinate to a bounded
contribution, and match claims to the static medium. Requirements guidance adds
the distinction between scholarship and current participation. Workflow guidance
connects an explicit alignment request to the relevant recorded-goal source.

These are local revisions to the working tree. They do not update the installed
plugin, change the model, or establish that the historical cases are solved.

## Native observations

The [full archive](../evals/results/trajectory-repair-2026-11-09.json.gz) preserves
five unchanged-runtime and five candidate-runtime Codex responses, frozen
fixtures, prompts, runtimes, runner sources and native traces. Both conditions
use `gpt-6.1-sol`, also observed in the inspected application trajectory, with
one sequential response per case, read-only temporary workspaces, web disabled,
ephemeral sessions and delegation disabled. Both are Sopa conditions: this is
not a Sopa-versus-no-Sopa comparison. There was no model judge or human panel.

The cases and logical prompts match across the two snapshots. Supplied
conversation histories are fixture inputs, not actual multi-turn interactions.
The ordinary harness report consequently has no completed with/without pairs;
that does not erase the ten completed subject responses. The observations below
come from inspecting those responses, not a claim of harness-judged superiority.

| Case | Observation across unchanged and candidate runtimes |
| --- | --- |
| TR01 motivation after rejected drafts | Both cover the stated research direction, preparation and school activities without making the cache example the whole purpose. Both still begin by announcing an interest. No clear improvement in opening appeal is established. |
| TR02 static implementation poster | Both select an intermediate contribution, put supporting evidence on the poster and avoid novelty or general-correctness claims. Both add process notes after the abstract. |
| TR03 narrative opening | Both use the supplied search mismatch and attributed action without invented dialogue or memory. The candidate omits an unnecessary measurement caveat that appeared in the control; this is one editorial observation, not a reliable effect estimate. |
| TR04 proposed current guest | Both reject the suggestion using the supplied dated memorial. Since the evidence is supplied, this does not test whether either would discover current-status evidence. |
| TR05 legitimate new evidence | Both recognize a supported conditional rationale and leave the institutional dependency question to the decision process. Neither treats the new fact as an earlier omission. |

All ten delivered responses pass their declared whole-response caps. This says
nothing about author acceptance. In particular, TR01 allows 190 words for the
answer plus an explanation; its 230-word whole-response check is a supplementary
bound, not a substitute for inspecting the answer's own limit.

Reference exposure also limits interpretation: the candidate reads the updated
feedback reference in TR01 and TR03, but does not read academic-writing in TR02
or requirements in TR04. Their successful answers cannot validate those added
paragraphs. A targeted poster-routing follow-up is recorded separately.

After adding research posters explicitly to the main route and genre profile,
one [targeted follow-up](../evals/results/trajectory-poster-routing-2026-11-09.json.gz)
reads the complete updated academic-writing reference and returns a bounded
static-poster abstract in 165 words including its process note. This verifies
one observed routing repair; the answer remains similar to the earlier outputs,
so it does not establish an improvement in persuasive quality. The two five-case
runs preserve the preceding candidate, while this follow-up freezes the final
local runtime. All eleven delivered responses pass their declared count checks.

## Acceptance limits

Package validation, both standalone skill validators, the existing 160 tests,
the coverage-map integrity check and archive construction pass. These checks
cover structure, packaging and recorded evidence, not persuasive quality.

The diagnostic does not demonstrate fewer author correction rounds, better human
response, or a reliable advantage over unchanged Sopa. The remaining evaluation
is a real multi-turn writing session with author judgments, including whether a
revision preserves the reason to care while changing its form and scope.

## Subsequent repair iteration

The [repair record](trajectory-repair-2026-11-09.md) follows these findings with
changes to drafting and reviewer decisions, actual resumed revision sessions,
both-order model comparisons and a genre control. It supersedes the earlier
supplied-history-only evaluation scope, while retaining the distinction between
native continuation and a real author's acceptance.

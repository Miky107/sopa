# Repairs from the trajectory findings

The [retrospective](trajectory-review-2026-11-09.md) is now followed by changes to
drafting decisions, review scope, both native reviewer definitions, and actual
revision-session tests. The changes address the observed mechanisms without
making one author's preferred opening a universal writing rule.

## Finding coverage

| Finding | Change | Relevant observation |
| --- | --- | --- |
| A technically strong recent project displaces the author's direction | Establish the working argument from the actual prompt, stated goal and attributed preparation before polishing | The environmental application retains its future research direction through three actual turns, while the poster remains completed implementation work |
| A factual or clear statement is treated as a persuasive one | Main and review entries and the skeptical-reader role explicitly assess what the reader can judge about the applicant, with a supporting passage | Two-order model comparisons prefer the revised environmental and archive sessions on usefulness and overall quality |
| A useful source episode disappears during rewriting | Preserve a shortlist of source episodes and compare the rhetorical function lost when removing one | The catalogue mismatch, applicant's action and archivist's approval survive the archive session's revisions and final tightening |
| Easier wording changes the argument or technical referent | Recheck the working argument after simplification; preserve the referent when explaining technical terms | An intermediate response changes inputs into files without support; the next recorded candidate uses source data instead |
| A reproducible example becomes the whole proposed contribution | Separate the contribution, its class of problem and the example supporting it; compare scope against venue and direction | The final poster explains inspectable data preparation through one bounded join example, without general correctness or novelty claims |
| Literature and delivery medium are checked too late | Position prior-work checks before a scope choice when research position matters, and match abstract promises to visible static evidence | The fictional packet uses an established-method implementation contribution and puts tables, outputs and the comparison on the printed poster |
| Current participation is inferred from old scholarship | Both entrypoints and the requirements role route current-person recommendations to current authoritative sources | The guest probe reads an index, older biography and newer notice; the candidate also reads the updated requirements guide |
| Revision notes or process assurances intrude into requested copy | Field-only and passage-only instructions take precedence over review-scope commentary | The revision sessions return the requested fields or statement without process notes |
| New information or a local preference is mistaken for an earlier writing failure | Preserve accepted constraints while distinguishing new facts and new preferences from known defects | The earlier supplied-history negative control remains retained; the live archive session adopts the new story-first preference only after the author requests it |
| A narrow decision accumulates irrelevant source caveats | Stop at findings that change the requested decision; author-stated interests do not automatically need outside corroboration | A targeted guest follow-up checks this last correction separately |

These are implementation and diagnostic observations. A passed source, count or
execution check is not a general claim of editorial effectiveness.

## Actual continuation rather than supplied histories

[run_revision_sessions.py](../scripts/run_revision_sessions.py) runs the
[fictional workspace](../evals/fixtures/revision-session-workspace.json) in
temporary workspaces. Two cases have three actual turns; a third retrieves
linked source files for a narrow invitation review. Each continuation uses the
exact returned native UUID. Every recorded turn preserves its input, native
events, output, field counts, reference exposure and workspace-change check.

The continuation interface follows the [official CLI documentation](https://learn.chatgpt.com/docs/non-interactive-mode#resume-a-non-interactive-session).
User configuration and rules are ignored; the requested execution policy is
read-only, with web search and delegation disabled. Tests cover exact-session
continuation, missing or changed identities, provider failure, source path
escapes, workspace mutation, output preservation and exact packet-byte snapshots.
Synthetic native logs persist for continuation. This is not a human-author study
or an operating-system security audit.

Three runtime snapshots were exercised on the same fixed requests:

- **Control:** the working tree after the first retrospective and routing repair.
- **Intermediate:** the new argument, source-episode, scope and participant checks.
- **Candidate:** an additional referent-preservation check after the intermediate
  simplification introduced an unsupported physical form.

Each snapshot completes seven turns with the same session identity within each
case, unchanged workspace files and passing declared field caps. The paired
control/candidate runs share the same model, client, original fixture hash and
frozen runner. The runtime snapshots differ intentionally. The shipping runner
also preserves the original fixture bytes rather than only its parsed JSON;
the archive supplements the earlier normalized snapshots with the matching
original packet text.

## Comparative observations

Six fresh model judgments compare control and candidate, once in each
presentation order for each case. They receive the source files and complete
user/request-response sequences, without this report, assessment notes, suspected
defects, preferred answers or runtime labels. These are source-informed model
comparisons, not first-contact reader invocations or independent human feedback.

| Session | Overall preference across the two orders | Interpretation |
| --- | --- | --- |
| Environmental motivation and poster | Candidate in both | Both remain supported; the candidate's final copy is easier to follow and connects the learning aim and comparison more directly |
| Archive statement | Candidate in both | The candidate preserves approval without expanding it into supervision, and connects practical experience to the methods sought more efficiently |
| Current guest suggestion | Order disagreement | Both correctly reject the suggestion; the comparisons establish no consistent quality advantage |

One environmental judgment alleges a one-word control overrun. The deterministic
counter measures the final control poster at **160/160** under the declared
whitespace convention. The alleged overrun is not accepted as a confirmed
failure. Task judgments disagree between presentation orders and remain marked
as such. The archive judges also differ in severity labeling, so their wording
is not promoted into a consensus severe-failure claim.

A separate mathematical-proposal opening control keeps an effective question-led
opening, declines an unnecessary personal story and respects critique-only scope.
It is a genre regression observation, not proof across all genres.

The final delivery snapshot adds the narrow-check stopping rule after both
invitation responses raised an irrelevant gap about project fit. One targeted
follow-up on that snapshot returns a supported 65-word recommendation without
that gap, and passes its count and execution checks. The two writing-session
comparisons retain the immediately preceding snapshot; they are not silently
relabeled as fresh full-session runs on the final narrow-review change.

## Retained evidence and limits

The [full session archive](../evals/results/revision-sessions-2026-11-09.json.gz)
retains all three runtime snapshots, the intermediate defect, native sequences,
frozen runners, both-order judgments and targeted follow-up. The separate
[genre-control archive](../evals/results/revision-genre-control-2026-11-09.json.gz)
retains its native source and output. An
[assessment record](../evals/results/revision-sessions-2026-11-09-assessment.json)
states the final delivery snapshot and the scope of each observation.

All cases are development cases seen during revision. No holdout, human
preference estimate, acceptance rate, reduced-round estimate or universal
superiority claim follows. The native role definitions and Codex adapters are
kept in parity and structurally validated; disabled delegation in these runs
does not validate actual specialist invocation. Current-source discovery here
means retrieving fictional linked local extracts, not live web research.

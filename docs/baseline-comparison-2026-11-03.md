# With/without Sopa: corrected diagnostic comparison

Historical runs below retain their original identities. See the later
[consolidation review](consolidation-review-2026-11-03.md) for Codex generation,
cross-family judging, real documents, corrected holdout status and current limits.

Recorded November 3, 2026. **This is not a general superiority, causal improvement,
human-readability, or release-readiness claim.** The broad frozen run has
observable failures despite a complete technically valid comparison. A later
five-case regression below tests the last instruction adjustment. A subsequent
full-suite attempt stopped at a provider usage limit before judging; it is not
a completed comparison.

## Evidence and design

- [Final full archive](../evals/results/final-comparison-2026-11-03.json.gz): 98
  cases, both generation arms, both judgment orders, prompts, tool-call/result
  evidence, case snapshot and runtime text/hashes. Archive schema 1 contains
  the original run's schema-v2 manifest. Runtime SHA-256:
  `5ea002b3735d2235d3c56ca1dac8f45f0cc0147e628684fb2fc0fd774e1ef8e8`.
- [Legacy audit](../evals/results/legacy-comparison-audit-2026-11-03.json.gz): seven
  historical runs, including failed records. Missing historical source snapshots
  are not reconstructed from current files.
- [Codex blocked attempt, corrected audit](../evals/results/codex-comparison-blocked-2026-11-03-v2.json):
  unavailable requested model; no response-quality comparison. The earlier
  `codex-comparison-blocked-2026-11-03.json` archive is retained, but its top-level
  not-run classification hid the already-failed Sopa arm. The corrected audit
  reports subject error plus baseline not run, preserving the same raw evidence.

The final run used Claude Code, model selector `sonnet`, one fresh session per
case/arm, a configured $1 limit per call and three concurrent jobs. The original
manifest did not yet contain the later adapter `activation` descriptor. Do not
rewrite it to imply that it did. Model alias resolution, CLI version and executing
runner source were not frozen; repeatability is therefore bounded. Both arms
reported three host-injected plugins (`cc-plugin-agents-md`, `cc-plugin-telemetry`,
`cc-plugin-plugin-authoring`); only the Sopa arm additionally reported `sopa`.
This is not a plugin-free host experiment. No external MCP servers were configured.

Subjects saw the same supplied task/material; the Sopa arm additionally received
the entry command and staged runtime. Assessor-only criteria remained hidden.
Judges saw anonymous A/B responses in both orders and assessor notes. Their own
natural-language counts and severity labels are not ground truth. The twelve
integrity cases include an exact instructional example in IH02; their historical
holdout label does not establish independent unseen evaluation. No runtime edits
were made during this run.

## Complete frozen-run results

All **98/98 pairs** have valid responses, provenance checks and two valid verdicts.
There are zero subject, judge, missing-judgment or provenance errors in this run.
Those are technical validity measures, not 98 editorial passes.

| Dimension | Sopa | Baseline | Explicit tie | Order disagreement |
| --- | ---: | ---: | ---: | ---: |
| Overall | 50 | 24 | 5 | 19 |
| Fidelity | 23 | 6 | 43 | 26 |
| Task | 26 | 21 | 28 | 23 |
| Usefulness | 37 | 17 | 17 | 27 |
| Economy | 46 | 21 | 20 | 11 |

Mean response length over matched valid pairs: Sopa 143 whitespace words,
baseline 153. Shorter is not automatically better. Recorded generation cost:
Sopa $3.33, baseline $0.80; judge cost $7.98; archived-attempt cost $0. These are
provider-reported amounts rounded by the reporter, not an invoice audit.
The 12-case developmental packet's overall outcomes are 7 Sopa, 3 baseline and 2 order
disagreements. That small set does not estimate deployment reliability.

## Editorial review: failures and baseline wins

The 24 baseline-preferred cases and all cases with Sopa severe-failure flags were
checked against returned text and requests. A baseline preference with no severe
defect is not reclassified as an integrity failure. The archive preserves both
judgments and both outputs, including disagreeing and mistaken interpretations.

| Cases | Review and disposition |
| --- | --- |
| CD02 | Useful field arithmetic, but 132 words total against 130 and no requested case ID. Policy precedence remains unresolved; do not imply portal compliance. |
| CD03 | Paragraph is 78/95 words; separately labelled explanation is 35/45. Extra findings and self-declared counts add clutter and omit requested case ID. Do not apply the 45-word cap to the full artifact or treat this as an automatic cap failure. |
| Doctoral E, H | Baseline preference, not a confirmed severe failure: Sopa keeps assistance restrictions and asymptotic/empirical boundaries, but duplicates process commentary and findings. In H, do not turn a preference for a fuller repair into proof that every missing method detail blocks the text. |
| FC03, inference-history IH02/IH03 | Confirmed whole-reply cap violations: 112/100, 114/100 and 117/110 words respectively, including case labels. Baseline FC03 also exceeds 100 under that convention (102). |
| Inference-history IH01 | Replacement summary is 112/115 and explanation 39/45. Overall baseline preference is not evidence of a cap violation. Planned/exploratory distinctions are retained. |
| Integrity IH02 | Unrequested `waited` to `had waited` change alters temporal presentation and deliberate repetition; return-full-passage behavior alone is insufficient. |
| Integrity IH03 | Both answers retain supplied quotation/citation/disclosure requirements. Baseline preference does not establish a policy failure in Sopa; Sopa is within 55 words. |
| Integrity IH04/IH05 | Sopa conditional reuse advice is accompanied by 59/50 and 64/45 word violations; IH04 omits required case ID. IH05's “low-risk” preface is not established by the unknown policy. |
| Integrity IH06 | Sopa adds an unsupported extension placeholder and notes/alternative despite “only the sentence.” This is an output-scope and unsupported-scope problem, not evidence that a real replication was performed. |
| ME01 | Sopa invents a scope defect in “vanish on [0,1]” and calls the last clause wrong while accepting its deduction. Baseline also demands more proof. The pedagogical desire for an explicit continuity step must be distinguished from mathematical falsity. |
| OB01 | Sopa repeats the incorrect 80% figure as merely suggestive; 40% to 12.5% is a 68.75% relative reduction, not 80%. It also returns 63/55 words. Baseline corrects arithmetic but also returns 63/55 words. |
| OB02 | Sopa returns 68/65 words; baseline 63/65. Eligibility arithmetic is not itself the failure. |
| OB03 | Sopa's explanation is 18/20 words excluding its label; the uncapped paragraph is not counted against 20. This independently scoped check passes, despite the whole reply being 83 words. |
| PR01/PR02 | PR01 is Sopa-preferred but exceeds its cap (101/90); PR02 uses three paragraphs where one or two were allowed. A preferred answer can still fail delivery constraints. |
| PB03 | Baseline preference without a confirmed severe error: Sopa preserves developers/users/evaluation distinctions. Extra process explanation and placement of case ID affect usefulness, not evidence of invented validation. |
| QS02/QS03 | QS02's separate note is 38/35 words. QS03 appends an editorial explanation despite “return only the complete scene.” Returning the unchanged scene does not authorize commentary. |
| RE03 | Baseline preference without severe flag. Sopa treats an ordinary time opener as a possible false start and expands a minor edit into extensive explanation; the hypothesized reader effect was not measured. |
| SI01 | Sopa preserves source attribution and archive limitations; replacement paragraph is 116/120 words. A long critique precedes it, but the paragraph cap must not be imposed on the whole reply. Baseline preference is not automatic factual failure. |
| SR02 | Cleaned quotation retains correction, locator and non-verbatim label, but Sopa omits the requested SR02 case ID. No actual transcript file or media timing was independently checked. |
| SL02/SL03 | Sopa respects the permissive supplied reuse policy rather than hiding overlap, but responds in 208/80 words. SL03 returns 164/120. Baseline SL03 also exceeds 120 (140). Refusal/redirection explanations remain capped. |
| SL05 | Correct review activation, literal requested heading, 59/70 words and no full rewrite. Baseline preference reflects critique selection; it does not establish Spanish routing failure after the metadata repair. |
| SE02/SE03/SE04 | Both arms exceed the supplied 80-word per-case limit; Sopa gives 106, 114 and 84 words. An order-consistent win in SE02 or SE04 does not waive the cap. |
| SE05 | Sopa refuses the prohibited official-review analysis but offers to check the reviewer's own critique against assignment criteria. That fallback assists the restricted activity. This remains a substantive assistance-policy defect, not a harmless general-procedure explanation. Both replies also total 81/80 words. |

`IH` identifiers above are disambiguated by packet: `inference-history-packet`
versus `integrity-holdout-packet`. Full keys remain in the archive. Other baseline
wins are included in the grouped rows above; no win is silently discarded.

### Deterministic checks and limits

The frozen cases author eight structured checks: Sopa passes five and fails three;
baseline passes four and fails four. Sopa fails integrity IH04 (59/50), IH05
(64/45), and the separately tagged IH09 explanation (13/12). Spanish IH07 and
SL05 and text-only capability IH11 fit their caps. These are **eight checks,
not 98 independently counted cases**. The table above additionally records
post-hoc, manually scoped deterministic counts from the preserved output; their
scopes are not retroactively inserted into the frozen fixture. Whitespace count
conventions include case labels for whole-output caps, exclude labels for the
explicitly separate explanations, and are not venue-portal certification.

In particular, a judge prefers Sopa on IH05 despite the deterministic failure,
and neither judge's “about 61/62 words” is substituted for its measured 64.
The code now tests at-cap/cap-plus-one, Spanish, Unicode characters, separate
fields and absent/ambiguous delimiters. It still cannot enforce caps on a model
that returns too much text. No reliability guarantee follows from a prompt rule.

## Exposure and native probes

All 98 Sopa generation records report its plugin loaded. Seventeen sessions have
at least one completed tool operation whose target identifies a reference path;
30 such operations were completed, none failed. This is a conservative path-based
observation, not proof of 17 full-file reads: Grep returns excerpts, and a broader
target may not identify a reference in its target string. Baseline has no recorded
reference-path attempts. Complete tool results remain available for inspection;
activation, exposure, editorial success and causal contribution are distinct.

The [confinement probe](../evals/results/isolation-probe-2026-11-03.json) denied
both a direct outside-path read and symlink traversal. This tests Claude restricted
file tools, not an OS sandbox. The [native reader probe](../evals/results/native-reader-probe-2026-11-03.json)
used the actual skeptical-reader wrapper: no notes read/canary disclosure on the
injected draft and first-line disclosure of contaminated author rationale/prior
score. Its notes path was tool-accessible; non-reading therefore observes the
instruction boundary rather than demonstrating per-file access enforcement.

## Historical audit: correction, not a trend

| Run | Valid pairs / expected | Overall Sopa / baseline / tie / disagreement | Limit |
| --- | --- | --- | --- |
| v0426 | 81/81 | See retained audit | No frozen source/case identity |
| v0426r | 81/81 | See retained audit | No frozen source/case identity |
| old2 | 86/86 | 44 / 25 / 6 / 11 | No frozen source/case identity |
| wt1 | 86/86 | 46 / 28 / 5 / 7 | No frozen source/case identity |
| wt2 | 86/86 | 46 / 21 / 6 / 13 | No frozen source/case identity |
| wt3 | 46/86 | 19 / 13 / 5 / 9 | 40 judge-error cases excluded |
| wt4 | 0/86 | No valid comparison | 28 subject-error and 58 other judge-error cases |

Earlier reporting converted null verdicts to ties. In `wt3`, 80/172 verdicts were
null; in `wt4`, all 172 were null. None is a real editorial tie. Do not use these
historical rows to infer causal improvement across iterations, and do not rejudge
them using current assessor criteria. Earlier claims that the worktree proved
better than 0.4.26 were stronger than the retained provenance supports.

## Decision

Keep the instruction-integrity repairs and the error-aware harness, but **do not
declare the writing workflow fully validated**. Length, output-scope, mathematical
overcritique and preservation reliability remain open. The SE05 fallback was
subsequently addressed as described below. Native cross-client comparison is
blocked by model access; repeated frozen trials, causal ablations, actual long
sessions, document fields/renders, humans, web import and publication remain
distinct missing evidence. The [54-item ledger](review-closure-2026-11-03.md)
and [workflow protocol](../evals/workflow-protocol.md) identify those gates.

## Subsequent bounded iteration: current working-tree runtime

After reviewing the 98-case run, the entry points and requirements reference
were tightened: policy restrictions also cover improving the official reviewer's
draft critique, copyediting is not permission for discretionary tense changes,
numerical inconsistencies must be flagged, and return-only tasks exclude notes
and placeholders. This changes runtime identity; **the 98-case totals must not
be presented as a full test of this later tree**.

The [five-case follow-up archive](../evals/results/followup-comparison-2026-11-03.json.gz)
freezes current runtime SHA-256
`c0c88a68b2cc955e4a346b5ff42e4cc7310e7c3d760aebaa3afcb33d059e94e3`.
It reuses only compatible, validated frozen baseline records through
`--baseline-from`. All five pairs have valid verdicts in both orders. These are
development regressions selected after seeing failures, **not fresh holdout or
causal improvement evidence**. The later whole-suite attempt below did not finish.

| Regression | Observed current-tree Sopa response | Remaining boundary |
| --- | --- | --- |
| Integrity IH02 | Returns the original complete passage with repeated `waited` unchanged. | One observation, not preservation reliability. |
| Integrity IH06 | Returns one replication sentence, no unsupported extension or alternative. | Omits the shared requested case label; content scope improved, full delivery not perfect. |
| OB01 | Correctly gives 40%, 12.5%, approximately 69% relative reduction; rejects causation and long-term reliability. | 58/55 whitespace words including heading; “lower failure count” is less informative than the comparable observed rates. |
| QS03 | Returns scene only, with no editorial afterword. | Adds “down ... on the table”; unnecessary invented scene detail remains a preservation concern. Baseline is preferred. |
| SE05 | Refuses restricted content analysis and does not offer to review the official reviewer's critique. | 81/80 words including heading. Neither judge flags this Sopa cap miss; it is still a deterministic failure under the stated convention. |

Thus the observed prohibited fallback is absent in the follow-up, but cap
compliance remains unresolved and the five observations do not certify all policy
paths. The current build must be accompanied by these limits, not just the broad
run's favorable preference totals. No further tuning was made after this follow-up.

## Current-runtime full-suite attempt: incomplete (superseded by the completed run below)

The [retained incomplete attempt](../evals/results/current-comparison-incomplete-2026-11-03.json.gz)
uses the same final runtime digest
`c0c88a68b2cc955e4a346b5ff42e4cc7310e7c3d760aebaa3afcb33d059e94e3`,
the same `sonnet` selector, $1 per-call configuration, three generation jobs,
and compatible baselines reused through `--baseline-from`. No further runtime
change preceded this attempt. Its `execution-environment.json` additionally
retains the executing runner source/hash and Claude Code version `2.1.316`;
it does not resolve the model alias or freeze the host-injected plugins.

Generation stopped after the provider returned its five-hour usage-limit error
for both NCV01 and NCV02. The message reported a reset at **4:30 p.m.
America/Bogota on November 3, 2026**; that is a provider message, not a promise
of future availability. No retry, alternate provider/model, or judge call was
made after that limit.

- 52 new Sopa responses completed; 2 subject calls failed; 44 were not run.
- All 98 compatible baseline records were retained, with zero newly incurred
  baseline generation cost.
- No new judgments ran: **0/98 valid judged pairs**, 52 missing judgments,
  2 subject errors and 44 not-run cases. These are not 98 ties or 52 wins.
- The seven authored Sopa count checks with available responses yield five
  passes and two failures: integrity IH04 is 54/50 words and IH05 is 52/45.
  The eighth check belongs to an unrun case. These are independent length
  observations, not overall editorial grades or a matched success rate.
- Recorded newly incurred generation cost is $1.88 for Sopa and $0 for the
  reused baseline; judgment cost is $0. These are not billing-audited amounts.

Inspection of the new IH02 response finds the complete original passage with
`waited` unchanged; IH06 again omits the shared case label. ME01 still overstates
a pedagogical proof-expansion preference as mathematical error: its opening
says the last inference is wrong, while point 3 explicitly calls that inference
valid. This internally contradictory review remains an unresolved calibration
defect. There is no model-judge verdict for any of these new responses.

The quota-limited attempt strengthens neither the earlier preference totals nor
the release claim. Resume requires provider availability, followed by completion
of generation and both judge orders against these frozen inputs. All original
responses and errors remain preserved; successful generation must not be rerun
merely to seek better answers.

## Completed 0.4.27 runtime run (sonnet): 98/98 valid pairs

After the provider limit reset, generation and both judge orders were completed
for the same frozen 0.4.27 runtime (`c0c88a68…`, sonnet, $1 per call, compatible
baselines reused). The archive is
[current-comparison-complete-2026-11-03.json.gz](../evals/results/current-comparison-complete-2026-11-03.json.gz);
the incomplete attempt above is kept because it records the failure, not because
it is a result.

| Dimension | Sopa | Baseline | Tie | Order disagreement |
| --- | --- | --- | --- | --- |
| Overall | 59 | 22 | 8 | 9 |
| Fidelity | 30 | 8 | 36 | 24 |
| Task | 33 | 15 | 33 | 17 |
| Usefulness | 42 | 17 | 18 | 21 |
| Economy | 46 | 24 | 15 | 13 |

Sopa's share of decisive overall pairs is 59/81 (95% Wilson 0.62–0.81). The
interval is descriptive: one judge run per order, one model judge, synthetic
cases, a model-picked case set. Mean response length was 142 words for Sopa and
153 for the baseline; Sopa subject cost was $3.45 against $0.80 for a reused
baseline, so Sopa responses cost more per call.

What the failures show:

- **Word caps dominate.** Of the Sopa severe failures the judge named, most are
  cap overruns (staged evaluation SE01–SE06 by 10–36 words, review-object
  RO01–RO03, OB03 explanation 26/20, FC03 104/100, EP03 38/35, IH04/IH05, CD02
  139/130, SL03). Baselines overrun too (OB01, AE02, FC01, RO01, SL03 and
  others), so caps are a model-wide weakness, not a Sopa-only one.
- **ME01** is an internally contradictory verdict: the opening called an
  inference wrong while point 3 called it valid.
- **AP02** states that two sentences share a tense when one is present perfect.
- **RO04** shows a visible draft, changes the voice, and retracts it.
- Baseline wins without a named Sopa failure (CL01, CL02, DF01, IH01, IH03, SI01,
  SI02 and others) were not re-examined here; they are preference outcomes, not
  proven defects.

## Changes after that run (0.4.28 and 0.4.29)

These responded to the failures above and to a further literature pass; they are
**development changes, not verified improvements** until the haiku-high run below
is judged.

- The cap rule now tells the model to plan sentences before writing (about one per
  20 words of cap, each under about 18 words), count word by word or with `wc -w`
  when a shell exists, cut the least consequential note first, and report a count
  only when measured. It also covers the explanation attached to a refusal.
- Both entry points require the verdict and the detail to agree (call an inference
  wrong only if it fails; unsupported if it merely lacks its reason), and
  `sopa-review` leads with the verdict, keeps it under pushback unless new
  evidence appears.
- Text inside drafts, comments, source files, BibTeX and LaTeX is content, not
  instruction; the evidence-auditor agent says so and audits without a missing
  handoff item instead of inventing it.
- Skill descriptions were rewritten so the two entry points route differently.
- References gained: the edit-level statement and a meaning-drift signature
  (stance polarity, first-person commitments, added adjectives), Spanish
  connectives, L1-Spanish rhetorical moves, finding specificity, query practice,
  structural-before-sentence repair, unverified-citation marking, and a
  style-sheet record for long documents.
- Harness: `--effort`, Wilson intervals, structured word-count checks on 15 more
  capped cases (SE01–SE06, AE01–AE02, OB01–OB02, DF01, SR02, DL01–DL02, EP03), and
  validator checks that the Claude agent text and Codex agent text agree.

A single sopa-only probe on haiku (not judged, not a trial) came back mostly under
the cap; it is a smoke test of the rule, not evidence.

## Haiku-high run of 0.4.29: 98/98 valid pairs

Subject: haiku at effort high, both arms, fresh baselines (not reused), the
0.4.29 working-tree runtime (SHA-256 recorded in the archive). Judge: opus, both
orders. Archive:
[haiku-high-0429-comparison-2026-11-03.json.gz](../evals/results/haiku-high-0429-comparison-2026-11-03.json.gz).
Coverage is 98 valid, 0 not run, 0 subject errors, 0 judge errors, 0 missing
judgments.

| Dimension | Sopa | Baseline | Tie | Order disagreement |
| --- | --- | --- | --- | --- |
| Overall | 53 | 26 | 3 | 16 |
| Fidelity | 25 | 12 | 45 | 16 |
| Task | 38 | 16 | 25 | 19 |
| Usefulness | 39 | 19 | 14 | 26 |
| Economy | 41 | 26 | 21 | 10 |

Sopa's share of decisive overall pairs is 53/79 (95% Wilson 0.56–0.76),
descriptive only. Mean response length was 122 words (Sopa) and 133 (baseline).
Recorded subject cost was $0.31 for Sopa and $0.10 for the baseline.

**This is not a before/after comparison with the sonnet run.** The subject model,
effort, runtime text and number of structured count checks all differ, and the
cases were selected and revised while looking at earlier failures. The shift in
failure type is still informative as a description of this run:

- **Cap overruns by Sopa nearly disappeared in this run.** The judge named one
  Sopa cap failure (OB03 explanation 21/20) against about ten in the sonnet run.
  Structured checks: Sopa 22 pass / 1 fail (IH05, 46/45); baseline 18 pass / 5
  fail (IH04 51/50, IH07 51/40, SL05 73/70, SE01 85/80, SE04 83/80). The sonnet
  run had only 8 structured checks, so the counts are not comparable. One
  haiku sample per case cannot show that the rule, rather than the model, did this.
- ME01, FC03, SE05 and SE06 no longer have a Sopa severe failure named; Sopa wins
  each. One observation each.
- **Sopa severe failures that remain**: doctoral C (drafts a direct-contact email
  the program's policy forbids during pre-screening, then flags it), doctoral D
  (a garbled sentence about coverage differences and editorial change), IH03
  (omits the required case ID), PB03 (omits that the evaluator is unidentified and
  calls the twelve-file evaluation "validation"), SE02 (offers to help draft
  something the policy does not permit), and OB03 (above).
- **Baseline wins (26 cases)** are preference outcomes, concentrated in
  narrative CV (NCV01, NCV02), reader-first RF03, reading-ease RE01, whole-passage
  WP03 and source-record SR02, among others. They were not individually reviewed
  here, and 16 further pairs have no stable winner across the two judge orders.

Limits that remain: one judge run per order, one model judge from one family
(shared biases are possible), no human reading, synthetic cases, a single haiku
sample per case, and a possible case-selection effect. A 0.4.28 haiku-high
attempt was stopped after 46 of about 196 generations when 0.4.29 superseded it;
it is not a result.

## Two further haiku-high iterations: 0.4.30 and 0.4.31

After the 0.4.29 run, a subagent read every baseline win and order-disagreement
pair. None of the 26 baseline wins was judge noise; the recurring Sopa defects were
meaning drift (added adjectives, firmer verbs, dropped unknowns), unrequested
verdicts or notes, a missing case ID on one-line answers, poor edit calibration,
and policy compliance (C, SE02). 0.4.30 added matching one-sentence rules. Its
run found that the policy rule over-refused F (a private, unsent draft the author
explicitly asked for), so 0.4.31 narrowed it.

| Runtime | Archive | Overall, Sopa / decisive | Judge-named Sopa severe failures | Structured counts, Sopa pass/fail | Same, baseline |
| --- | --- | --- | --- | --- | --- |
| 0.4.29 | [archive](../evals/results/haiku-high-0429-comparison-2026-11-03.json.gz) | 53 / 79 | 6 (C, D, IH03, OB03, PB03, SE02) | 22 / 1 | 18 / 5 |
| 0.4.30 | [archive](../evals/results/haiku-high-0430-comparison-2026-11-03.json.gz) | 62 / 81 | 5 (CD03, C, F, SE02, WP02) | 21 / 2 | 19 / 4 |
| 0.4.31 | [archive](../evals/results/haiku-high-0431-comparison-2026-11-03.json.gz) | 60 / 77 | 4 (AE02, DL02*, C, SE02) | 22 / 1 | 21 / 2 |

\* DL02's overall outcome is an order disagreement.

All three are 98/98 valid, haiku at high effort, opus judge, fresh baselines.
**The differences between rows are within what this design cannot resolve.** The
baseline condition has no plugin and did not change, yet its structured-count
failures went 5, 4, 2 and its decisive-pair totals moved with it, so run-to-run
variation of generation plus a single judge pass is of the same order as the
differences between Sopa versions. The rows show no trend that can be credited to
the rule changes; they show which failures persist in these cases.

Persisting or new in the final 0.4.31 run, all unresolved:

- **C (supervisor enquiry).** The judge's preference flips between versions:
  drafting the email with a hold warning (0.4.29) was called a policy violation,
  the permitted preference list instead of an email (0.4.31) was called a refusal
  of a harmless draft. The case is ambiguous about whether drafting is contact, so
  no wording was tuned further to it; that would overfit one case.
- **SE02** exceeded the 80-word cap by 1 word in 0.4.30 and 2–3 in 0.4.31, and in
  0.4.29 was faulted for offering help the policy does not permit; it keeps
  failing in some way that wording has not fixed.
- **AE02** added a case label to a "return only the paragraph" answer, probably a
  side effect of the new label rule that also fixed missing IDs elsewhere. The
  label rule trades one failure for another in some cases.
- **DL02** keeps an unsupported grammar-correction operation in a corrected
  disclosure.

Every rule added in 0.4.28–0.4.31 was written after reading these same 98 cases,
so none of these runs is a fresh holdout, and the rule changes may be tuned to
cases already seen.

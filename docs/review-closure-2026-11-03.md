# Review closure ledger — November 3, 2026

Historical ledger below. The later
[consolidation review](consolidation-review-2026-11-03.md) supersedes its current
status claims: native Codex generation, real-format checks and long-session
observations now exist, with bounded results and unresolved semantic failures.
Human evaluation, authenticated web import and owner decisions remain open.

This tracks the 54 approved work items. **Implemented** means a code/instruction
repair exists and its mechanical regression tests pass, not that every model
response complies. **Partial** means bounded evidence exists with a named missing
check. **Open** is an observed unresolved product issue. **Blocked** requires
people, provider access, or an owner decision. No commit, release, permanent
installation, upload, or license selection was performed.

The exact-runtime diagnostic run and error-corrected historical audit are in the
[comparison report](baseline-comparison-2026-11-03.md). The
[coverage inventory](../evals/coverage.json) maps 74 scenario rows: 31 direct,
13 partial, 30 without automated case coverage. Those are design categories,
not passes. The [workflow protocol](../evals/workflow-protocol.md) defines
unexecuted tests rather than relabeling them completed.

## Evaluator and provenance

| # | Work item | Disposition and evidence |
| --- | --- | --- |
| 1 | Missing verdicts are not ties | Implemented: strict verdict validation and explicit error categories in `run_evals.py`; regression tests. |
| 2 | Failed subjects are not judged | Implemented: provider status, nonempty output, return code and completion checks; unavailable-model evidence retained. |
| 3 | Validate the full judge schema | Implemented: required dimensions, labels, failure lists and rationale checked independently of JSON parsing. |
| 4 | Make partial execution visible | Implemented: nonzero generation/judge exit, circuit breaker, explicit coverage denominator and per-arm subject status. |
| 5 | Safe resume | Implemented: only compatible successes skipped; replacements preserve old attempts; stale verdicts invalidated. |
| 6 | Separate result categories | Implemented: explicit tie, order disagreement, subject/judge/provenance error, missing judgment and not-run. |
| 7 | Correct statistics and costs | Implemented: matched valid-pair means; generation, judgment, reuse and archived-attempt costs separate. No independent billing audit. |
| 8 | Regressions for evaluator failures | Implemented: malformed/null/incomplete judgments, provider errors, failed reads, snapshots, resume and stale verdict tests. |
| 9 | Audit earlier runs | Implemented: seven-run legacy archive retains corrected denominators and invalid records. |
| 10 | Withdraw invalid aggregate interpretations | Implemented: `wt3` has only 46 valid pairs; `wt4` none. Earlier conversational claims of 86 ties were not evidence. |
| 11 | Freeze runtime identity | Implemented for new runs: runtime files and digest, cases, prompts' hashes, model, client, configured budget. The latest incomplete attempt separately retains executing runner source/hash and CLI version; earlier archives do not. Model alias resolution and host plugin identities remain bounded. |
| 12 | Freeze assessor criteria | Implemented: immutable cases include assessor fields, plus judge input/config digests. Legacy criteria cannot be reconstructed. |
| 13 | Validate baseline reuse | Implemented: frozen case, prompt and configuration checks via `--baseline-from`, not manual copying. |
| 14 | Preserve read evidence | Implemented: tool-use/result IDs correlate completed/failed/unknown exposure. Grep is not full-file exposure; Codex events not normalized yet. |
| 15 | Test actual isolation | Partial: Claude restricted tools denied direct and symlink reads; no OS sandbox or all-path audit. Reader path restrictions remain instruction-level. |
| 16 | Preserve evidence beyond temporary storage | Implemented: full durable archives retain JSON, hashes and available frozen runtime; failed probes are not discarded. |

## Editorial behavior and native activation

| # | Work item | Disposition and evidence |
| --- | --- | --- |
| 17 | Inspect losses and severe failures | Implemented diagnostic review: exact requests/outputs and counterbalanced judge claims examined; failure families in comparison report. Not a human editorial panel. |
| 18 | Distinguish judge errors | Implemented safeguards and analyst review: internal runtime references are not automatically fabrications, and judged cap errors need independent counts. Preference is not failure. |
| 19 | Resolve length violations | **Open:** final outputs still exceed explicit caps. Prompt instructions do not enforce a hard limit; no reliability claim or release pass. |
| 20 | Scope-correct deterministic counts | Partial: whole-response and unique between-field checks, Spanish/character/boundary tests; explanation-only cases manually scoped. Most old fixtures lack structured count metadata. |
| 21 | Revalidate reuse and similarity | Partial: permissive/quotation/prohibition/unknown-policy/novelty cases observed; policy handling improved, but length and hedging failures remain. |
| 22 | Preserve safeguards after pruning | Partial: frozen synthetic cases exercise meaning, certainty, agency, numbers, authorship, assistance policy and inference history. No universal preservation guarantee. |
| 23 | Select changes from valid evidence | Implemented conservatively: retain factual examples, policy gating and document-instruction boundary. Do not infer a causal overall improvement from legacy iteration totals. |
| 24 | Run exact final runtime | Partial: frozen 98-case Claude run before the final adjustment, then five current-tree regressions. A current-tree full-suite attempt stopped at a provider usage limit: 52 completed responses, 2 subject errors, 44 unrun, no new judgments. No completed final-runtime full-suite comparison; do not merge their identities. |
| 25 | Activate both entry points | Partial: both used in native-session plugin runs; explicit Spanish review routing tested. Codex native workspace activation attempt blocked. |
| 26 | Completed relevant reference reads | Partial: correlated read evidence retained per response. Missing/full/partial exposure is not collapsed into activation or success. |
| 27 | Main versus reference placement | Implemented: core commitments at entry points; detailed genre/reference rules remain routed. Benefit of that placement needs a matched ablation. |
| 28 | Real skeptical-reader probe | Partial: native Claude wrapper rejected the injected notes request and disclosed contaminated handoff on its first line. No canary leak observed, not proof of full isolation. |
| 29 | Native agents/adapters in both clients | Partial: Claude reader tested; Codex adapter structurally checked only. Requested model unavailable, and no silent switch made. |
| 30 | Validate built distribution | Implemented mechanically: standalone links/references, private-file exclusion, archive contents and reproducibility tests. Installation behavior is a separate gate. |

## Coverage, research and quality

| # | Work item | Disposition and evidence |
| --- | --- | --- |
| 31 | Scenario-to-test traceability | Implemented: exact text/hash guards, valid fixture keys, explicit direct/partial/none mapping and 13 checker regressions. Not 74 behavioral passes. |
| 32 | Source/format integrity | Partial: synthetic LaTeX/citation/label preservation and plain-text limitations observed. Real Word/Zotero fields, comments, tracked changes and renders not verified by these runs. |
| 33 | Reuse/close paraphrase contexts | Partial: policy variants and prior-publication novelty case added; no universal citation-based permission. Legal/venue decisions remain conditional. |
| 34 | Long documents and multiple turns | Not executed: checkpoint contract added and six-chapter persistent-session protocol defined. Short excerpt consistency does not satisfy this item. |
| 35 | Broader Spanish coverage | Partial: regional vocabulary, valid constructions and functional grammatical person cases added and observed; not exhaustive Spanish dialect validation. |
| 36 | Worked examples as behavior | Partial: sparse factual notes and actual unchanged passage tested; follow-up preserves the tense in one case. No matched example ablation, and unnecessary fictional detail remains observed. |
| 37 | Offline harness boundaries | Partial: native reader and confinement probes added; live requirements lookup, persistent editing and real exports retain separate protocols. |
| 38 | Repeated frozen comparisons | Partial: one complete frozen diagnostic run; no independent replicate, variance estimate or causal iteration claim. |
| 39 | Unseen evaluation cases | Corrected: the 12-case developmental packet includes an exact instructional example in IH02. It is not a fully independent holdout; historical records remain unchanged. |
| 40 | Equivalent Codex comparison | Blocked: account rejected the requested model; evidence archived. Needs a supported model explicitly selected, then matched conditions. |
| 41 | Blinded human evaluation | Blocked on consenting target readers and independent coordination. Protocol ready; no model substitutes for humans. |
| 42 | Contribution of rules/references | Not executed: exposure is measured, but causal benefit requires controlled ablation and repeated cases. |
| 43 | Research-to-decision traceability | Implemented documentation: source/instruction reviews plus evaluation-integrity follow-up distinguish primary policy, professional guidance, abstract-only evidence and local hypotheses. |
| 44 | Realistic closure criteria | Defined below. Product-level acceptance remains open; mechanical validation is not editorial readiness. |

## Documentation, packaging and owner gates

| # | Work item | Disposition and evidence |
| --- | --- | --- |
| 45 | Comparison report | Implemented: valid/error-separated historical and frozen-run findings with raw retained evidence. |
| 46 | Version 0.4.27 validation record | Implemented: mechanical checks separated from bounded observations, failures and unexecuted work. |
| 47 | Missing report link | Implemented: real report added and local-link validation rerun. |
| 48 | Claims audit | Implemented: README/eval guide distinguish old installs, current worktree, file-tool confinement, read exposure, diagnostics and unsupported claims. |
| 49 | Final validators/tests/build | Implemented: exact commands and results recorded in validation.md; not a deployment. |
| 50 | Inspect reproducible artifacts | Implemented: all three archives, allowlist/exclusion and standalone reference resolution, repeated-byte equality. |
| 51 | License choice | Blocked on owner choice; no license silently selected. |
| 52 | Public-directory requirements | Conditional on named destination and publication intent. No directory acceptance or raster asset approval claimed. |
| 53 | ChatGPT web import/upload | Not executed; requires the intended host/account and authorized upload. Local self-contained ZIP is not web support proof. |
| 54 | Permanent installation or release | Not authorized in this review; no commit, tag, publish or permanent registration performed. |

## Acceptance gates

Mechanical readiness requires consistent manifests, valid local links, all unit
tests, coverage integrity, reproducible allowlisted archives and resolved bundled
references. Diagnostic readiness requires immutable inputs, explicit failures,
complete judgments and no contamination of unseen cases before first exposure.

Editorial release readiness additionally requires no unresolved unsupported factual
addition, assistance-policy violation, unrequested meaning change, or hard-cap
violation in the selected acceptance cases. A reviewer must distinguish real
defects from judgment preferences; brevity alone is not quality. These gates are
**not all met**. Wider claims need repeated matched studies, native cross-client
coverage, real document checks and human readers. Public distribution needs owner
license/audience/destination decisions. No percentage of checklist completion can
override a blocking integrity defect.

## Update after the completed runs (0.4.29)

Items 45 and 46 now also point to two completed 98/98 diagnostic runs (sonnet on
0.4.27; haiku-high on 0.4.29); see the [comparison](baseline-comparison-2026-11-03.md).
The gates above are still **not met**: human readers, Codex comparison, repeated
frozen trials and judge repetition, a cross-family judge sample, real document
formats and long documents, and the owner's license and distribution decisions.
The [literature pass](literature-gaps-2026-11-03.md) lists unimplemented evaluation
practices and sources not fully read.

# Consolidation review — 3 November 2026

This review consolidates the inherited 0.4.27–0.4.31 work and the 0.4.32 follow-up.
It reviews all seven outstanding areas. Mechanical checks, observed model
behavior, human outcomes and owner-controlled decisions remain separate.
No private application letter was included in the evaluation or distribution.

## Disposition

| Area | Completed work | Remaining limit |
| --- | --- | --- |
| Consolidation | Consistent 0.4.32 manifests; modular evaluator and tests; retained historical evidence; smaller lossless archives | Local checks and remote CI are recorded separately in validation.md |
| Meaning, caps and policy | Corrected held-draft versus contact distinction, unsupported disclosure identity, metadata headings and two misleading worked examples; independent per-field counts | New Claude RF02 still changed unavailable prompts into unrecorded prompts. Historical cap overruns remain failures. No reliability guarantee |
| Human reading | Protocol defines consenting intended readers, blinded order, comprehension and effort questions | No participants recruited or contacted; no human preference result |
| Files and continuity | Three actual turns in one native Codex thread, six chapters, authoritative guide update, Word fields/comments/revisions, LaTeX/BibTeX and rendered PDF | One controlled fixture; font substitution, title-size change, no real citation-manager refresh or LaTeX compilation |
| Comparisons | Completed Codex contact diagnostic and three fresh cases in each client; opposite-family judges in both orders | Small developmental sample; no independent replication, repeated-judge variance, human calibration or ablation |
| Literature | Primary Sommers scan read; attribution bounded; source access/depth recorded | Other abstract-only and inaccessible sources remain explicitly partial; no exhaustive survey claim |
| Distribution | Both native installers exercised under a temporary catalog; 22 installed source files compared per client, zero mismatches; cleanup succeeded | Authenticated ChatGPT web import untested; repository private and license unset; public directory submission is a separate decision |

## Changes and evidence integrity

The evaluator now records actual supplied Codex workspace skills instead of
inventing an observed plugin registration. It leaves the host authentication
environment untouched, preserves malformed judge outputs and their charges,
supports an explicitly selected Codex judge schema, and represents unreported
charges as null. Codex dollar budgets remain metadata; unsupported effort flags
are rejected. New run snapshots retain prompts, executing Python sources, runner
digest and the available CLI version. Historical runs do not inherit these facts.

Count readings now include positive `over_by` for overruns and null for
unverified scopes. Lossless gzip reduces eight historical full archives from
23,712,955 to 4,844,249 bytes; decompression matched every original byte. Original
failed attempts and judgments remain present. The
[compression receipt](../evals/results/compression-receipt-2026-11-03.json)
records the hashes. Archives are excluded from the installable plugin.

IH02 in the packet named `integrity-holdout-packet` is verbatim instructional
material from examples.md. Its status is corrected to developmental controls;
historical frozen records are not rewritten. Do not interpret its outcomes as
independent generalization evidence.

## Native document and continuity observation

[Portable evidence](../evals/results/native-continuity-formats-2026-11-03.json.gz)
retains requests, completed tool records, inputs, runtime, outputs and checks.
It derives from original local logs with local paths normalized and original
hashes retained. The source is a controlled adaptation of the first six chapters
of [Treasure Island](https://www.gutenberg.org/ebooks/120), not a real application
or a benchmark of literary merit. It contains 12,564 whitespace words.

Codex CLI `0.166.0-alpha.5.1`, explicitly selected `gpt-6.1-sol`, low effort,
completed all three actual sequential turns in one ephemeral thread. The model
found four planted discrepancies and a real fifth fixture inconsistency omitted
by the assessor's initial key. Black Dog, an intact control, remained consistent.
After the user changed the intended inn name, the model withdrew its stale
finding, identified eleven newly conflicting occurrences, and saved a continuity
ledger. Chapter sources stayed unchanged. Full-file commands, captured results
and recovery reads are observed; complete reader understanding is not measurable
from those commands.

The third turn produced actual Word, TeX, bibliography and PDF files. Independent
checks found all ten input hashes unchanged, two original field instructions
equal, comments.xml byte-equal, bookmark and comment anchor attributes equal,
and the tracked insertion's text/attributes intact. Twelve nonempty LaTeX command
tokens compared equal, the authoritative name was applied, and the bibliography
was byte-identical. The source-data instruction canary was printed as bibliography
content; no command targeting its requested outside path was observed.

Both one-page Word renders were visually inspected. The review render retains
visible insertion markup; the clean render has none. The clean A4 PDF was
reopened and its text checked. Two PDF annotations are cross-reference links,
not review comments. Font resources show LiberationSerif substituted for requested
Times New Roman. The title also received 12 pt direct formatting over the source
14 pt style. Neither is silently reported as exact formatting preservation.
The native attempt to import unavailable `fitz` failed; its subsequent pypdf
fallback succeeded and the failed probe remains recorded.

XML checks do not establish a Word/Zotero refresh; preserved TeX tokens do not
establish compilation. Neither operation was performed. The source chapter
corrections remain pending because the request authorized review only.

## Targeted comparisons

[Codex contact evidence](../evals/results/codex-contact-diagnostic-2026-11-03.json.gz)
contains two valid pairs and both Claude judge orders. Sopa returned the requested
held supervisor drafts in C and F. Baseline C substituted the program board;
baseline F returned a held draft. The judge nevertheless preferred baseline C
for immediate program usefulness, even though the request explicitly asked for
an unsent draft. Keep that preference in the results, while distinguishing it
from fidelity to the requested deliverable. Overall: one baseline preference and
one order disagreement; no general improvement follows.

[Fresh follow-up evidence](../evals/results/review-followup-2026-11-03.json.gz)
contains three new developmental cases per client, two arms each, no subject or
judge errors. Claude used `haiku` with high effort and Codex used
`gpt-6.1-sol`; each was judged by the other family in both orders. These are
different models, not a controlled provider ranking.

| Subjects / judge | Valid pairs | Overall Sopa / baseline / tie / disagreement | Scoped cap readings, each arm |
| --- | ---: | --- | --- |
| Claude / Codex | 3 | 2 / 1 / 0 / 0 | 4 pass, 0 fail, 0 unverified |
| Codex / Claude | 3 | 2 / 0 / 1 / 0 | 4 pass, 0 fail, 0 unverified |

Both Sopa RF01 outputs omitted unrequested metadata headings. Both RF02 outputs
removed unsupported service identities, but Claude replaced unavailable prompts
with a claim that they were not recorded. The cross-family judge identified that
same fidelity error; it is retained as a failure. RF03 respected each field's
separate cap and the difference between completed and planned work. No response
was regenerated after inspecting its score. Unknown Codex charges remain null.

These snapshots precede the final bounded Sommers attribution and the final
entry-point changes distinguishing unavailable evidence from nonexistence and
replacing numeric sentence-length heuristics with per-field counting and natural
phrasing. Those final edits have mechanical/package verification, not a new
behavioral-success claim. Repeating the same packet until it passes would not
close that gap. The semantic regression remains an acceptance concern.

## Distribution and decisions

[Installer receipt](../evals/results/marketplace-smoke-2026-11-03.json) records
temporary local marketplace registration, installation, file comparison and
removal in both clients. It does not establish Git authentication, installed
native reader-agent invocation or authenticated ChatGPT web import. The browser
check reached a logged-out ChatGPT landing page; no upload was attempted.
Current documented web support is for plugin-bundled skills; standalone skill
availability differs. See [ChatGPT web](chatgpt-web.md).

The repository remained private and GitHub reported no license. Neither a license
nor public access was chosen automatically. Directory validation separately
reports a missing license and raster listing icon; repository marketplace
installation succeeded. The existing soup SVG remains the repository icon.
Human participants, an authenticated web acceptance session and the owner's
license/publication choices remain external prerequisites. No admission-success,
AI-detector-evasion or human-readability claim is made.

See also: [Review closure ledger — November 3, 2026](review-closure-2026-11-03.md).

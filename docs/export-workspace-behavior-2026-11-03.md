# Source folder to editable document and PDF

3 November 2026 UTC. The [eight-file exercise](../evals/fixtures/export-workspace.json)
and Sopa 0.4.24 were pinned at
`e4a65b0cd0f5b026d11a6d10a5f9d3a0d9f28823`. The
[record](../evals/results/export-workspace-codex-2026-11-03.json) retains the
request, normalized commands, source/read/output hashes, native text and builder,
coordinator review, format checks, and incomplete-delivery status.

**The native task did not complete within its 180-second observation window.**
It produced the statement, DOCX, and a rendered PDF. The coordinator completed
final PDF placement and the review separately; that does not turn the native
observation into a fully passed workflow.

## Setup and actual source exposure

One fresh Codex CLI 0.166.0-alpha.5.1 main-`sopa` session used its configured
default model, whose exact identifier is absent from the trace. A uniquely named
temporary marketplace installed the pinned source; only catalog names changed.
The task ran ephemeral with workspace-write permission and an explicit boundary
around the case, helper scripts, and previews. No prior response, assessment plan,
private file, or real applicant was supplied. No browsing, delegation, contact,
submission, or task upload occurs in the observed commands.

The environment bridge explicitly provided host document/PDF skills, bundled
Python/Node, and LibreOffice paths. This tests integration in that prepared
environment, not default availability of those tools on every host. The native
process used bundled dependencies and ran both authoring markers successfully.

The complete input-glob output matches the concatenated fixture bytes. Five pure
runtime-read commands match pinned source bytes: the entry point, eight distinct
references, and several rereads. The eight references are genres, document types,
doctoral applications, requirements, evidence, feedback, writing, and review.
Mixed commands also read host helpers and already-read evidence guidance; they
are retained without treating successful execution as proof of complete exposure.
Repeated reading is observable, but its effect on completion time was not isolated.

## What was produced, by whom?

| Stage | Native observation | Coordinator action |
| --- | --- | --- |
| Source selection and drafting | Reads the fictional current records, superseded excerpt, feedback, training description, and synthetic tone example; writes the complete statement | Inspects factual scope and source-to-passage relationships |
| Count | Builder computes and asserts 386 body words against 360–420 | Independently counts the saved body using whitespace-delimited words |
| Editable export | Creates DOCX, inspects styles, removes title decoration/theme overrides, and rebuilds | Checks native DOCX structure without editing it |
| PDF/render | Runs the bundled renderer twice; the final render contains one page | Views that final page and compares extracted text with the body/title |
| Final placement and review | Missing `application.pdf` at the requested root path and `review.md` when the harness times out; no completed-turn event or final response | Copies `qa/application.pdf` unchanged to the final path and writes the review |

The harness terminates the native CLI at timeout and then removes the temporary
registrations. Before completing files, the coordinator finds no surviving
workspace-specific `codex exec` process. The original native status and file
inventory remain preserved. The writing task was not restarted. A 180-second
bound is a test constraint, not a universal product latency requirement.

## Content and reader assessment

The statement keeps the applicant's checking/documentation role distinct from
the colleague's photography and supervisor's direction. Catalogue descriptions,
distinct ledgers, and missing dates are not collapsed into people, events, or
undated original records. The map-legend check restricts the original inference
without inventing a construction chronology. Superseded leadership, publication,
AI extraction, secured access, and supervisor claims are not used as achievements.

A question about incomplete descriptions follows the supplied lesson. Training
is connected to source criticism and interpretation of missing information;
the rotation and supervisor choice remain prospective. The source hierarchy and
permissions are unusually explicit, so this is not independent reconstruction
of an ambiguous real dossier or a real policy audit.

The continuous argument is assessable, but several separate sentences repeat
limits: missing-event coverage, unverified construction dates, and unsecured
future access. The latter partly repeats working context. The coordinator flags
their possible redundancy for author review while retaining native prose in the
record. That is an editorial judgment, not an observed human response. The tone
sample is synthetic; author recognition and reading ease are unmeasured.

## Artifact checks

- DOCX body and Markdown match after whitespace normalization; PDF extraction
  matches the same body plus the required title.
- There is one A4 page, with section dimensions/margins matching 25 mm within
  Word's twip rounding. Five normal body paragraphs resolve to 12-point Times
  New Roman and 1.15 line spacing; the title uses Word's Title style.
- The PDF embeds Liberation Serif subsets through the bundled renderer. This
  meets the fictional serif-category instruction, not exact Times New Roman
  embedding. Its complete text is extractable; every viewer's selection behavior
  was not tested.
- The inspected document contains no tables, explicit header/footer parts,
  comment parts, tracked insertions/deletions, or visible paragraph border.
  Author and last-modified-by properties are blank.
- The coordinator viewed the only final rendered page: no clipping, overlap,
  missing glyph, extra page, or title rule was observed. This is a visual check,
  separate from text/structure comparisons.
- The final PDF is byte-identical to the native QA PDF. Native Markdown and DOCX
  are unchanged by the coordinator. All eight input hashes remain unchanged.

An initial apparent literal-escape defect inferred from a serialized command
was refuted by direct file and OOXML inspection: Markdown has a real newline,
and the DOCX has five body paragraphs. No prose/paragraph repair was needed.
Trace representation alone must not be promoted into a confirmed artifact bug.

## Scope of the result

This adds checked DOCX/PDF artifacts to the earlier
[multi-file text pilot](multifile-writing-behavior-2026-11-03.md), while retaining
incomplete native delivery and separately attributed coordinator completion.
It does not establish a native success rate, full suite coverage, causal effects
of the 0.4.24 entry-point change, real application readiness, human interest, or
scientific validity. Claude, ChatGPT web, other export stacks, long documents,
and real author feedback remain outside this observation. Generated documents,
previews, and raw logs remain outside the plugin repository.

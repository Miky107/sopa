# Native bilingual guide-page observation

Observed 3 November 2026 UTC, installed Sopa 0.4.14 in Codex CLI
0.166.0-alpha.5.1, source commit
`dad83d3800a3b4e4ce39f1afcbb0bfb5c8029848`. The configured model identifier
was not exposed. This is source interpretation, not document authoring or an
actual application.

The [request fixture](../evals/fixtures/korean-form-request.json) pins three
rendered pages of the real guide described in the
[Korean source comparison](korean-application-research.md). Native image
arguments supplied those pages; no guide transcription or expected answer was
included. The installed skill was invoked explicitly, with offline, read-only,
ephemeral execution in an empty temporary directory. Repository research,
saved results, personal sources, form filling, and submission were excluded.

The [exact result](../evals/results/korean-form-codex-2026-11-03.json) preserves
the prompt, response, source/image hashes, actual runtime commands, local count,
and cleanup. Two successful read commands returned the main skill and four
references; their complete output bytes match the pinned commit. The three
image hashes were unchanged, the case directory contained no files, and removal
of the temporary plugin and marketplace succeeded. Images supplied at startup
do not expose a separate image-reading trace or establish attention to every
visible detail.

The response retained the Korean preparation restriction, field-specific
requirements, and the distinction between locked information and replaceable
uploads. It cited printed pages and the guide cycle without claiming live-portal
verification. Its 84 whitespace-separated tokens, including list markers, meet
the requested ceiling under that local convention. It omitted the time-zone
label, which remains a deadline-summary defect.

One explicitly prompted, preselected-page exercise does not establish general
bilingual reliability, full eligibility or assistance-policy review, portal
counting behavior, current opportunity availability, or human reading benefit.
No runtime change or version increment was inferred from this observation.

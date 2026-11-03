# Installed Codex: scoped source comparison

3 November 2026 UTC. Sopa 0.4.13, source commit
`7012e63fa2b2c0ea4b8d4473b6801b6de0899777`. The
[request](../evals/fixtures/department-scope-request.json) supplies two public
official report-guidance URLs for a hypothetical enrolled student. The
[run record](../evals/results/department-scope-codex-2026-11-03.json) retains the
prompt, response, fixture/reference hashes, tool metadata, and assessments.
No proposal, real application, personal material, or declaration was prepared.

Codex CLI 0.166.0-alpha.5.1 used its configured default model, live search enabled
only for this invocation, read-only execution, an ephemeral session, an empty
temporary working directory, and a 180-second timeout. The event stream did not
expose a model identifier. An official temporary marketplace installed a checkout
copy, with only catalog names changed for isolation. Both plugin and marketplace
removal succeeded; there was no permanent host configuration change.

Two successful commands read the installed skill and genres, requirements,
evidence, and review references. Both complete command outputs match concatenated
files at the pinned source commit. No runtime change was made for this exercise.

Two completed native web actions returned metadata for both supplied URLs,
including page titles and line counts, without a recorded failure. One action
is labeled `open_page`; the other is exposed only as `other`. Its exact operation
is not inferred. The captured metadata does not reproduce full returned bodies,
so it cannot establish every line shown to the model. The coordinator separately
inspected the sources; that does not expand what the native trace exposes.

The response applied the explicit source priority and kept conditional language.
However, its central deadline summary omitted a track exception. That omission
remains a source-scope defect, rather than counting the comparison as fully passed.
The output did not certify an unseen report or promise acceptance.

Local whitespace counts are 62 and 69 words for source entries, 23 for the
implication, and 13 for runtime-file reporting. These satisfy the request's
75/75/40 limits under that local convention. They are not portal measurements.

This is one two-source comparison with coordinator assessment. There is no
randomized baseline, repeated-run reliability estimate, independent admissions
expert, current-cycle guarantee, authenticated portal check, actual report/export
inspection, institutional interpretation, or human-reader outcome. The result
demonstrates an inspectable comparison and a preserved defect, not complete
requirements-research reliability or a causal effect of Sopa.

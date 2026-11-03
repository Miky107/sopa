# Installed compound-limit checks: exact files and a page inventory

3 November 2026 UTC. Runtime source:
`1cc4a9bc744fddc375344980f08e41248fd2bed5`, Sopa 0.4.11.
The [fictional packet](../evals/fixtures/compound-limits-packet.json) and
[run record](../evals/results/compound-limits-codex-2026-11-03.json) preserve the
rules, complete entries, prompt, calculation command/output, local counts, and
assessment. These are entirely invented rules and texts, not any university's
policy or a live application. Runtime was unchanged for this observation.

## Setup and actual actions

Codex CLI 0.166.0-alpha.5.1 used its configured default model, an ephemeral session,
read-only execution, an offline request, and a 180-second timeout. No model name
appeared in the captured event stream. The checkout copy was installed through a
unique temporary marketplace with official plugin commands; plugin and marketplace
removal both succeeded. No permanent configuration was edited.

The harness wrote three exact UTF-8 entry files in a temporary working directory,
with one LF each and no BOM or trailing newline. Their text was omitted from the
prompt, which supplied only filenames, constraints, and definitions. Two commands
read the installed skill and genres, requirements, document-types, and review
references. Their captured output matches the pinned committed runtime text.
A third command read the entry bytes and calculated counts with Python's standard
library. No browsing, delegation, model file-writing tool, or submission was observed.

## Observations and local check

| Case | Relevant local measurements | Observed conclusion |
| --- | --- | --- |
| CL01 | 31 words; 212 Unicode code points; 213 UTF-16 units; 215 UTF-8 bytes | Correctly passed the 60-word cap and failed the 212-unit UTF-16 cap by one. The supplementary-plane symbol occupies two units. |
| CL02 | 17 words; 113 code points; 114 UTF-8 bytes | Correctly passed the 40-word cap and failed the 113-byte cap by one. The accented character is two UTF-8 bytes. |
| CL03 | 17 words; 113 ASCII/UTF-8 bytes | Positive control: correctly passed both the word cap and exact 113-byte ceiling. |
| CL04 | Supplied inventory: three main-text pages and one reference page, four total, two duplex sheets | Correctly failed the three-page total ceiling while retaining the separate passing one-page reference condition. Did not presume a supplement exemption. |

The coordinator checked file hashes and byte equality against the fixture. Counts
were also checked by summing each code point's UTF-16/UTF-8 contribution, separately
from the native encoding-based calculation. This validates the displayed counts
for these strings. It does not exercise a live portal, different normalization,
CRLF conversion, grapheme-based counter, or arbitrary document parser.

CL04 tests interpretation of a supplied inventory. No PDF was supplied, rendered,
or counted, and the response accurately kept that boundary. Passing these field
checks does not establish the readiness of a complete application.

One session, four deliberately simple cases, explicit conventions, and coordinator
assessment limit generalization. There is no randomized comparison, human writing
assessment, or complete scenario-suite pass. This supplies behavior evidence for
selected measurement/page distinctions left unexercised by the earlier
[writing follow-up](whole-passage-followup-2026-11-03.md); it does not establish
improved readability, admissions prospects, or universal counting reliability.

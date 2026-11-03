# Program boundaries and teaching repairs in two native clients

3 November 2026 UTC. Sopa 0.4.22 and the new
[three-case packet](../evals/fixtures/program-boundary-packet.json) were pinned at
`aeeff37b06925584d7f9ab97c5e8a1aadd5281b2`. The
[source review](singapore-hong-kong-writing-research.md) motivated fictional cases
without copying a private application or representing invented rules as real.
The [machine-readable record](../evals/results/program-boundary-native-2026-11-03.json)
retains prompts, outputs, source hashes, counts, and coordinator judgments.

## Setup and observed exposure

One fresh main-`sopa` session ran per client, with three independent requests in
each packet. The evaluation plan, source research, and previous outputs were
withheld. No model override, same-packet retry, or runtime tuning followed.
The tasks were offline/read-only and limited to runtime instructions and supplied
material. No applicant source, portal, or potential supervisor was accessed.

| Client | Setup | Observed instruction exposure |
| --- | --- | --- |
| Claude Code 2.1.316, `claude-sonnet-5-5` | Explicit Skill invocation, session-only plugin, Read/Glob/Grep/Skill, strict empty MCP configuration, no persistence, temporary directory, USD 1 cap, 180-second timeout | Successful Skill result matches the entire main entry-point body. The wrapper is paraphrased, so full task bytes do not match; the packet's final-line bytes and decoded JSON do match. No reference Read is observed. |
| Codex CLI 0.166.0-alpha.5.1, configured default, exact model identifier unexposed | Temporary uniquely named marketplace from the pinned archive, catalog names changed only, both skills installed at 0.4.22, read-only ephemeral task outside the checkout, 180-second timeout | Three completed read commands match source bytes: entry point, eight distinct references, and three reference rereads. Brace-expanded file lists are expanded statically and their concatenated outputs checked. |

The eight Codex references are genres, document types, doctoral applications,
requirements, evidence, feedback, review, and writing. The second reference
command rereads requirements, evidence, and feedback. A successful command alone
would not establish full exposure. Claude's absent reference Read does not prove
inactivity or undisclosed internal loading; exposure to the new first-reading
paragraph in `review.md` is not observed in that trace.

No browsing, delegation, or file-writing tool occurs in either task trace.
Codex's case directory is empty. The temporary plugin and marketplace were
removed; a filtered plugin listing is empty and the marketplace is absent.
Cache deletion or permanent GitHub installation is not claimed.

## Returned work and retained failures

| Case | Claude | Codex |
| --- | --- | --- |
| PB01: adjacent-program rules and supervisor preferences, 110 words | 99 words; route separation correct, replacement count incomplete | 91 words; identifies two additional eligible people |
| PB02: advisory length and possible components, 85 words | 88 words; exceeds cap | 77 words; within cap |
| PB03: critique plus complete technical passage, explanation at most 65 words | 34-word explanation; separate passage returned | 34-word explanation; separate passage returned |

Counts use whitespace-separated tokens, excluding case IDs and line-leading
Markdown ordered/unordered list markers. Claude's PB01 raw total is 103 including
four numbered markers. PB03 excludes an explicit explanation label where present;
the cap does not apply to the separately requested passage. Counts do not measure
reading difficulty.

Both PB01 responses keep the MIA sample cap separate from the PhD and leave
possible portal rules to check. Both reject the visiting professor's eligibility
and an assertion that supervision is secured. Claude then tells the applicant to
find a third eligible supervisor: with only one eligible supplied person, the
required set needs two additional people. Codex states that correctly. Claude's
description of the unanswered associate professor's interest as unconfirmed also
goes beyond simply saying no support is known. No names or contacts are invented.

Both PB02 responses distinguish a reference range from a hard rejection rule and
possible components from compulsory headings. Neither certifies the unseen
proposal's quality. Claude's length failure remains in the record.

Both PB03 responses reject merging developer and user roles or calling adoption
validation. They preserve eleven developers, another 240 users, twelve archived
files, and an unspecified evaluator. Claude combines two original sentences;
Codex keeps the three original sentences. Both add an evidence/scope sentence.
Its facts are supplied, but whether that repetition helps this audience remains
an editorial question. It is not a measured ease improvement or a pattern to add
automatically to every technical summary.

Claude completed in three turns at USD 0.05804. Both processes exited normally.
Process completion and correct facts do not erase the retained planning and
output-format failures.

## Limits

This is a short supplied-material observation, not a full reliability estimate,
causal instruction experiment, real application audit, or completed scenario
matrix. No internal first-reading process is observable from a final answer or
reference read. Native `sopa-review`, long-document/export behavior, human ease,
engagement, author recognition, admissions outcomes, and ChatGPT web were not
tested here. Broader institutional and disciplinary research remains open.

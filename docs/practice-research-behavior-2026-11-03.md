# Practice-research preparation in two native clients

3 November 2026 UTC. Existing Sopa 0.4.21 instructions were pinned at
`b996159a7bedf92f86f277d0e796fa4f97a98031`. A Git comparison with the previous
published snapshot confirms unchanged skills, agents/adapters, manifests, and
marketplace files. The [packet](../evals/fixtures/practice-research-packet.json)
contains three new fictional requests. Research, its assessment plan, and earlier
outputs were excluded. The [record](../evals/results/practice-research-native-2026-11-03.json)
preserves prompts, responses, source hashes, counts, and coordinator judgments.

## Setup and actual exposure

One fresh `sopa` session ran per client without a model override, same-packet
retry, or runtime tuning afterward. Both were offline/read-only and confined to
runtime instructions plus inline material. No actual application or thesis was
prepared, no art was viewed, and no examiner or potential supervisor was contacted.

| Client | Setup | Observed exposure |
| --- | --- | --- |
| Claude Code 2.1.316, `claude-sonnet-5-5` | Explicit Skill invocation; session-only plugin; restricted Read/Glob/Grep/Skill; strict empty MCP configuration; no persistence; temporary directory; USD 1 cap; 180-second timeout | Complete main entry-point expansion matches source. Forwarded task and packet bytes match. No reference Read occurs; this does not establish detailed-reference exposure or inactivity. |
| Codex CLI 0.166.0-alpha.5.1, configured default, exact model identifier unexposed | Temporary uniquely named marketplace from `git archive`; only catalog names changed; both skills at 0.4.21; read-only ephemeral execution outside the checkout; 180-second timeout | Three completed `cat` commands match full source: entry point, six distinct references, and a requirements reread. The six-reference command uses brace expansion; its expanded paths and concatenated output match the pinned files. |

Codex's distinct references are genres, document types, academic writing,
requirements, writing, and review. A successful command is not used as a proxy
for complete exposure; output bytes are checked. No browsing, delegation, or
file-writing tool appears in either task trace. Codex's case directory is empty.
Temporary registrations are removed and filtered listings confirm absence;
deletion of every cache and GitHub installation are not claimed.

## Returned work

| Case and limit | Claude | Codex |
| --- | --- | --- |
| PR01: recommend a scholarly sample from metadata, 90 words | 84 words | 78 words |
| PR02: proposed practice-research account, 140 words, one/two paragraphs | 101 words, two paragraphs | 86 words, two paragraphs |
| PR03: supplied final-thesis count and proposed relabelling, 90 words | 82 words | 83 words |

Counts use whitespace-separated tokens, excluding case IDs and line-leading
Markdown list markers. Claude's PR01 raw total including four list markers is
88; both raw and adjusted totals are retained. Arithmetic operators inside
paragraphs remain in the whitespace convention. All totals meet these caps.

Both PR01 responses select A for its described scholarly function, distinguish
the diary and poems from the requested sample, and leave full text, references,
counting scope, and export to check. Neither invents a grade, acceptance odds,
or a completed read-through. Claude's assistance/authorship check partly repeats
facts already supplied; it is not evidence that permission was missing.

Both PR02 accounts connect a question about material page-order possibilities
with making two structures, photographs/dated annotations, and critical written
comparison. They preserve three completed books versus planned inquiry, without
inventing an audience study, metric, measured benefit, publication, or priority.
Claude ends with several stage/absence statements. These are factual but repeat
the working brief; their usefulness in clean copy remains an editorial question,
not an observed reader failure or benefit. No runtime rule was changed afterward.

Both PR03 assessments derive 5,750 counted words and 250 excess, exclude the 800
identifying-caption words, and reject renaming explanatory labels without
changing their function. Both distinguish the supplied inventory from an actual
file recount. Claude's alternative of restructuring still requires a reduction
in counted content; reformatting alone would not meet the rule.

Claude completes in three turns at USD 0.0627421. Codex usage is retained without
guessing its hidden model identity or price. No process failure or repeated
writing task occurs in this observation.

## Limits

The tasks provide unusually explicit rules and narrow evidence. Their invented
caption/label definition does not resolve every ambiguous real institutional
case. A sample inventory is not a portfolio or full essay; no image, artwork,
recording, or scholarly source is actually evaluated. These observations do not
establish a reliability rate, causal instruction effect, creative-research merit,
admission/degree outcome, or complete scenario coverage. Native `sopa-review`,
long-document/export, live portal, ChatGPT web, and human ease/interest remain
untested here. Broader institutional and disciplinary research remains open.

See also: [Practice research: portfolios, arguments, and doctoral stages](practice-research-writing.md).

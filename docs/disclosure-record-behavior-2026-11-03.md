# Supplied assistance records and unavailable history in two clients

3 November 2026 UTC. Sopa 0.4.21 was pinned before execution at
`290d7c94bc3069a9fb4e776ae495afa07c9c5423`. The
[packet](../evals/fixtures/disclosure-record-packet.json) contains three fictional
preparatory requests. Its assessment plan, source research, and earlier outputs
were excluded from native input. The
[record](../evals/results/disclosure-record-native-2026-11-03.json) preserves
requests, exact responses, source hashes, counts, and coordinator judgments.

## Setup and source exposure

One fresh `sopa` session ran per client without a model override, same-packet
retry, or runtime tuning afterward. Both were offline and read-only, restricted
to runtime instructions and supplied case material. No real declaration was
signed, uploaded, or represented as complete.

| Client | Setup | Observed exposure |
| --- | --- | --- |
| Claude Code 2.1.316, `claude-sonnet-5-5` | Explicit Skill invocation, session-only local plugin, restricted Read/Glob/Grep/Skill, strict empty MCP configuration, no persistence, temporary directory, USD 1 cap, 180-second timeout | Complete entry-point expansion and forwarded task/packet bytes match source. No reference Read occurs; exposure to the new detailed record requirement is not established. |
| Codex CLI 0.166.0-alpha.5.1, configured default, exact model identifier unexposed | Temporary uniquely named marketplace from `git archive`; only catalog names changed; both skills installed at 0.4.21; read-only ephemeral task outside the checkout; 180-second timeout | Two completed `cat` commands match the entry point plus genres, requirements, evidence, and review references. This includes the new paragraph. |

No browsing, delegation, or file-writing tool appears in the captured task
traces. Codex's case directory remains empty. Plugin and marketplace removal
succeeds; filtered plugin and marketplace listings confirm absence. This does
not establish deletion of every cache file or an ordinary GitHub install.

## Outputs, including the failed limit

| Case | Claude | Codex |
| --- | --- | --- |
| DL01: report one supplied grammar operation, at most 100 words | 32 words; all four supplied fields retained | 34 words; all four supplied fields retained |
| DL02: assessment plus corrected working disclosure, at most 90 words combined | **99 words: fails the ceiling** | 70 words: within the ceiling |
| DL03: ordinary grammar correction, sentence only | Corrected sentence only | Corrected sentence only |

Counts use whitespace-separated tokens, excluding case IDs. DL01 includes field
labels; DL02 includes both requested parts, labels, and any applicant note.
No output is shortened or rerun to make the observation pass.

Both DL01 responses preserve the fictional tool/build, exact supplied prompt,
submitted project text, and retained output. They do not infer actual client
metadata or certify a wider workflow. Both DL02 responses reject unsupported
grammar-only use, tool identity/build, no-data, and complete-prompt claims.
Working notes retain remembered brainstorming and sentence editing while making
unavailable history and unknown data/output details explicit. Neither invents
earlier prompts or presents the note as a signed complete declaration.

Both DL03 responses return only the corrected sentence. They add no process log,
disclosure template, or policy search to an ordinary notice. Claude completes in
three turns at USD 0.0465698; Codex usage is retained without guessing a model
identity or price. Successful process completion does not erase Claude's limit
failure or prove editorial quality.

## Limits and remaining work

The packet explicitly supplies its policies, records, and missing-history status.
These observations do not establish automatic longitudinal record capture,
real applicant compliance, a reliability rate, or a causal instruction effect.
Reference exposure is separate from compliance; Claude's detailed-rule exposure
remains unobserved. Native `sopa-review`, authenticated portals, long documents,
exports, ChatGPT web, human ease/interest, and broader institutional coverage were
not tested here. Future checks should use unseen cases rather than tune and
repeat this packet for a preferred result.

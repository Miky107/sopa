# Source records and authorized cleaning in two clients

3 November 2026 UTC. Sopa 0.4.20, pinned before execution at
`55f00b38898b6277d087a9e0a07c0a5cfd12240c`. The
[packet](../evals/fixtures/source-record-packet.json) contains two fictional
author-preparation tasks. Its assessment plan, source research, and earlier
responses were excluded from native input. The
[record](../evals/results/source-record-native-2026-11-03.json) preserves prompts,
responses, source hashes, mechanical checks, and coordinator judgments.

## Setup and observed exposure

One fresh `sopa` session ran per client without a model override, same-packet
retry, or instruction tuning afterward. Both tasks were offline and read-only,
limited to runtime instructions and the inline material.

| Client | Setup | Actual source exposure |
| --- | --- | --- |
| Claude Code 2.1.316, `claude-sonnet-5-5` | Explicit Skill invocation; session-only local plugin; restricted Read/Glob/Grep/Skill; strict empty MCP configuration; no persistence; temporary directory; USD 1 cap; 180-second timeout | The complete entry-point expansion matches source. Forwarded task and packet bytes match. No reference Read occurs. |
| Codex CLI 0.166.0-alpha.5.1, configured default model, exact identifier unexposed | Temporary uniquely named marketplace from `git archive`; only catalog names changed; both skills installed at 0.4.20; read-only ephemeral task outside the checkout; 180-second timeout | Two completed `cat` commands match source bytes: the entry point and genres, academic-writing, and review references. The evidence reference is not read. |

Neither trace establishes exposure to the new detailed source-record rule.
Correct responses cannot be attributed to that change, particularly because
the user tasks explicitly state the preservation and cleaning boundaries.

No browsing, delegation, or file-writing tool appears in the captured task
traces. The Codex case directory remains empty. Temporary plugin and marketplace
removal succeeds; filtered plugin and marketplace listings confirm their absence.
This does not claim deletion of every cache or a GitHub installation check.

## Returned passages

Both SR01 responses return the complete passage, correct two surrounding
subject–verb agreement errors, and retain the recording locator. The three
transcript lines match the supplied bytes, including repairs, pause notation,
overlap brackets, identifiers, spaces, and line breaks. Codex adds a Markdown
code fence around those unchanged lines; Claude leaves them unfenced. Neither
adds analysis or editorial notes.

Both SR02 responses explicitly label the rendering as cleaned rather than
verbatim, repair grammar, remove pause notation, and retain the correction from
Tuesday to Thursday. Both keep the complete interview locator and add no event
or motive. Each deliverable has 16 whitespace-separated words, including label
and locator but excluding its case ID, within the requested 55-word limit.

Claude completes in three turns at USD 0.0408264. Codex usage is retained in the
record without inferring a hidden model identifier or price. No process failure
or repeated writing task occurs in this observation.

## Limits

These are coordinator checks against short, explicit fictional tasks. They do
not establish general source fidelity, human ease or interest, research validity,
a causal instruction effect, or long-document behavior. No native `sopa-review`,
export, live policy, ChatGPT web, or human-reader assessment occurred. Broader
institutional research and reader evaluation remain open.

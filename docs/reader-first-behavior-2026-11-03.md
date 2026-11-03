# Reading ease as a core revision criterion

3 November 2026 UTC. Sopa 0.4.18, pinned before execution at
`a88b7a23ef89443e3dd0980d4d71f8ef5bf46336`. Both entry points now make ease for
the intended reader and fidelity to voice explicit alongside correctness.
Effective wording can remain; continuous reading checks whether local polish
has buried the point or slowed the sequence. Formal and technical prose remain
within scope. Detailed guidance and reference requirements are unchanged.

The [three-case packet](../evals/fixtures/reader-first-packet.json) contains
synthetic Spanish and English material, not private drafts or human-authored
voice samples. The [record](../evals/results/reader-first-native-2026-11-03.json)
retains responses, prompts, source hashes, exposure checks, and failures.

## Setup and actual exposure

The same packet ran once through `sopa-review` in a fresh session per client.
The assessment plan and prior responses were excluded. There was no model
override, same-packet retry, or subsequent instruction tuning. Tasks were offline
and read-only, confined to runtime instructions and the inline material.

- Claude Code 2.1.316 used `claude-sonnet-5-5`, an explicit Skill invocation,
  session-only local plugin, restricted Read/Glob/Grep/Skill tools, strict empty
  MCP configuration, no persistence, a USD 1 cap, and a 180-second timeout.
  The full entry-point expansion matches the source; no reference Read occurs.
  Skill arguments preserve the decoded packet but omit the surrounding task
  wrapper and reserialize its JSON. Full task bytes are not preserved; the outer
  user message still contains the offline/read-only restrictions.
- Codex CLI 0.166.0-alpha.5.1 used its configured default model; the exact model
  identifier is absent from captured events. A temporary unique marketplace
  installed both skills at 0.4.18 from `git archive`; only catalog names changed.
  Read-only ephemeral execution used an empty temporary case folder and a
  180-second timeout. Six completed `cat` outputs match the source exactly:
  the review entry point plus genres, academic writing, review, revision evidence,
  and writing. The case folder stayed empty. Temporary plugin and marketplace
  registrations were removed, and their absence rechecked through native lists.

These exposure observations do not prove attention to every instruction. Claude's
missing reference reads remain a routing failure. Cleanup does not mean every
client cache file was deleted or that an ordinary GitHub install was tested.

## Returned work and failures

| Case | Claude | Codex |
| --- | --- | --- |
| RF01: compare a direct progress email with ceremonial wording; Spanish feedback, at most 80 words | Chooses A with concrete wording comparisons; **104 words, over the cap** | Chooses A with concrete wording comparisons; 64 words |
| RF02: edit a methods paragraph without changing the analysis | Preserves three per-run timeout fractions, their median 0.08, the pre-threshold client-cancellation exclusion, and the distinction from pooling | Preserves the same specified analysis |
| RF03: review a quiet fictional opening without explaining its implication | Returns the complete original unchanged | Returns the complete original unchanged |

Counts use whitespace-separated tokens in all RF01 feedback, excluding the case
heading. Neither client rewrites RF01's versions when critique was requested;
RF02 and RF03 contain only the requested passages under their case headings.
Keeping RF03 is a local scope observation, not a universal exact-string test of
naturalness. RF02's checks preserve the specified estimand; they do not validate
the underlying research or demonstrate easier reading.

Claude also says the supervisor understands a phrase immediately: an unmeasured
reader prediction. Its characterization of the two tasks as the cause is stronger
than observing their conflicting attempts followed by a successful rerun. Its
suggestion to clarify whether completion was error-free remains a question,
not an established result. Those issues are retained rather than scored away.
The session completed in three turns at USD 0.0521621. Codex usage is preserved
without inferring an unobserved model identity or price.

## What remains unknown

The first case explicitly asks for a direct tone. Choosing A is therefore not a
blind, unprompted preference result, and the synthetic versions do not establish
human-versus-model writing differences. Two short sessions provide no reliability
estimate or causal comparison of instruction wording. No independent editor,
human reader, actual author recognition, long-document/export check, selection
outcome, or ChatGPT web assessment occurred.

The [first-reader protocol](../evals/reader-session.md) remains proposed, not
executed. Understanding, reported effort, desire to continue, and author
recognition still need separate observations before claiming human benefit.

# Complete passage delivery: two clients and both entry points

3 November 2026 UTC. Sopa 0.4.17, committed before execution at
`26027fdc19b8ab25eb7d23e7f07bae8d57a00aa3`. The
[three-case packet](../evals/fixtures/edited-passage-packet.json) contains new
synthetic passages. Its assessment plan and earlier responses were excluded.
The [record](../evals/results/edited-passage-native-2026-11-03.json) preserves
final responses, prompts, actual reads/invocations, source hashes, and cleanup.

## Scope and setup

The earlier [review-object control](review-object-behavior-2026-11-03.md)
announced no changes without returning the requested text. The new delivery rule
is in both entry-point bodies, rather than only in a reference. It distinguishes
requested edited text from critique-only feedback; required reference routes
remain unchanged.

The same packet ran once per skill in a fresh session per client: four sessions
total, with no model override, later tuning, or retry. All work was offline and
restricted to runtime instructions and the inline fictional packet.

| Client | Native setup | Source exposure |
| --- | --- | --- |
| Claude Code 2.1.316 / `claude-sonnet-5-5` | Session-only plugin, restricted Read/Glob/Grep/Skill tools, strict empty MCP configuration, no persistence, temporary directories, USD 1 cap and 180-second timeout per run; explicit Skill invocation and replayed messages | Both complete entry-point bodies match the pinned source. Neither session reads references. |
| Codex CLI 0.166.0-alpha.5.1 / configured default model, exact identifier unexposed | Temporary uniquely named repository marketplace built from `git archive`, native plugin install, read-only ephemeral sessions outside the checkout, 180-second timeout per run | Completed reads of the installed entry points match the source exactly. The new delivery clause is present in each returned file. |

Only marketplace catalog names changed in the temporary source. Both skills
installed together at 0.4.17. No browser, delegation, or write tool was observed.
The two Codex case folders remained empty. Its temporary plugin and marketplace
were removed, and their absence was rechecked through native lists. The test
does not claim that every client cache file was deleted or that an ordinary
GitHub install was exercised.

## Returned artifacts

| Case | Claude `sopa` | Claude `sopa-review` | Codex `sopa` | Codex `sopa-review` |
| --- | --- | --- | --- | --- |
| EP01: copyedit an already correct notice | Full original, exact wording and two paragraphs | Same | Same | Same |
| EP02: correct plural subject agreement | Full passage; only the necessary verb correction; British spelling, timing, and unperformed later check retained | Same | Same | Same |
| EP03: feedback only, maximum 35 words | 32 words | 32 words | 29 words | 21 words |

EP01/02 contain no editorial notes within their final deliverables. EP03 is
feedback rather than a rewritten passage in every response; no reason for a
schedule change or later attendance result was invented. Earlier generic Codex
status messages are recorded separately from case deliverables. Counts include
all final case feedback, excluding its header. Judgments of ease remain model
editorial assessments, not observed human experiences.

The two Claude sessions completed in three turns each, costing USD 0.0383858
and USD 0.0350482. Codex usage is preserved in the record; no unobserved model
identity or price is inferred.

## Reference use remains inconsistent

Claude reads no references despite exposing both entry points. Codex reads
genres and review in both sessions, adding writing for `sopa`. Its
`sopa-review` session omits writing despite the reading-ease case and that entry
point's instruction to load it. Full matching reads establish access in those
instances, not attention to every rule. The complete-passage observations do
not repair or erase these routing limits.

## Limits

This is a narrow delivery/scope observation with explicit short requests. The
new packet asks for complete text more explicitly than the earlier control, so
there is no identical-prompt baseline or isolated instruction effect. Four
sessions do not establish a general reliability rate. There was no independent
editor, human reader, long-document/export check, live application-policy audit,
or selection outcome. No same-case tuning, retry, or forced reference injection
followed. Raw logs and temporary source material stay outside the repository.

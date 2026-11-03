# Native exposure: parsed command, instruction body, and missed reads

3 November 2026 UTC. Sopa 0.4.15 unchanged. This follows the
[audience-ease observation](audience-ease-behavior-2026-11-03.md) and the
[preregistered instrumentation protocol](../evals/native-observability.md).
The [record](../evals/results/native-exposure-claude-2026-11-03.json) preserves
source commits, exact prompts and outputs, actual tool arguments, source hashes,
counts, and audit reports. All writing material is synthetic.

## What the two runs establish

Both fresh restricted Claude Code 2.1.316 sessions used `claude-sonnet-5-5`,
the local session-only plugin, the same AE01 facts, read/skill tools, empty MCP
configuration, temporary directories, no session persistence, USD 1 caps, and
180-second timeouts. Stream-JSON input and replayed user messages were enabled.
No runtime wording or expected answer was changed.

| Observation | Replayed direct command | Explicit `Skill` control |
| --- | --- | --- |
| Source committed before the run | `9b105c3178313904b151e735fada48a4e9b0b772` | `d539c304a3abf6a74233fdb96bf5a8ef3bb6aa47` |
| Plugin registered and skill advertised | Yes, 0.4.15 | Yes, 0.4.15 |
| Original whole AE01 prompt preserved | Exactly | No: invocation instructions changed |
| Requested writing task preserved | Exactly in the prompt and replayed arguments | Exactly in the prompt and actual `Skill` arguments |
| Direct command parsing visible | Yes, host command framing | Not the requested invocation path |
| Successful `Skill` result | No model-originated call | One |
| Complete source instruction body exposed | Not observed in the emitted messages | Yes, exact body match after the successful call |
| Reference reads | None | None |
| Returned paragraph | 62 words | 58 words |
| Native turns / cost | 1 / USD 0.0172022 | 3 / USD 0.0348812 |

The runtime and fixture bytes are identical between these two source commits.
Both paragraphs meet the single-paragraph and 85-word limits. Neither count nor
native process success certifies an editorial gain.

## Exposure and compliance remain separate

In the direct-command run, the replay contains the original writing task inside
host command framing, but not the full Sopa instruction body. This is evidence
of parsing, not proof of every instruction internally supplied or omitted.
Official [skills documentation](https://code.claude.com/docs/en/skills) describes
direct expansion without requiring a model-originated `Skill` call. The earlier
absence of such a call must not be interpreted as an established activation
failure.

The explicit control is stronger: one successful `Skill` result is followed by
a user-role instruction message containing the complete pinned body, with the
expected base-directory framing. The body hash matches the source. This is
verified exposure in that control, not merely an assistant's claim of using Sopa.

However, no reference tool call followed. The exposed
[main skill](../skills/sopa/SKILL.md) explicitly asks for the genre reference;
that read did not occur. Other relevant reference use also cannot be claimed.
Making the body visible did not establish compliance with reference routing.
No runtime patch, forced reference injection, or additional control retry was
used to hide this result.

## Editorial observations and limits

The replayed edit expands the concise expert update and repeats its business
qualification. That information is supported, but its value for this audience
is unresolved. The explicit control keeps the before/after numbers and
unmeasured outcomes; its final pronoun introduces an unclear relationship, and
its causal caveat has a debatable implication. These are coordinator judgments,
not observed confusion, reading effort, or preference.

The [offline auditor](../scripts/audit_claude_trace.py), committed at `3378788`,
reproduces the registration/parsing/exposure/read distinctions from both raw
streams. Its tests reject false exposure from registration, launch status,
replayed text, failed/wrong invocations, altered bodies, and incomplete reads.
They validate those mechanical distinctions, not model attention or all possible
client formats. It neither runs a model nor assigns prose quality scores.

There is no randomized baseline, repeated control, independent editor, real
reader, or causal claim about invocation effects. Different invocation wording
and stochastic outputs prevent that inference. Raw traces stay outside the
repository; the reviewed record omits local installation paths and instruction
message bodies. No permanent installation, host setting, or author document
changed. Reference routing reliability and human reading outcomes remain open.

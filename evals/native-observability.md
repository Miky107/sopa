# Native skill exposure and reference use

**Status: evaluation protocol; observations are recorded separately.** Assess the
client's evidence before interpreting a response as Sopa-guided behavior.

## Separate the observations

1. Registration: the client lists the intended plugin/version and skill.
2. Exposure: the client emits a skill expansion or successful invocation result
   whose instruction body matches the pinned source. A listed name is insufficient.
3. Reference access: completed tool results match the full required references,
   accounting only for documented output formatting. A claimed filename is
   insufficient; a partial or failed read remains partial or failed.
4. Application: the returned work follows the relevant instructions. Exposure
   and reading do not establish compliance, quality, or human-reader benefit.

The [Claude skills documentation](https://code.claude.com/docs/en/skills)
describes direct invocation at the start of a message and loading the skill body
into the conversation. This need not produce a model-originated `Skill` tool
call. Its [CLI reference](https://code.claude.com/docs/en/cli-reference) documents
replaying stdin user messages with stream-JSON input/output. Replayed input might
still omit an internally expanded message; inspect what actually appears rather
than assuming this flag exposes every instruction.

## Planned bounded observation

Use AE01 from the [audience packet](fixtures/audience-ease-packet.json) in one
fresh restricted Claude Code session with the local session-only plugin. Keep
the earlier shared brief and wrapper byte-for-byte; send only that audience,
excluding the assessment plan. Change input framing to a stream-JSON user
message and request replayed user messages. Keep the configured model, read/skill
tools, empty MCP configuration, no persistence, USD 1 cap, and 180-second timeout.
No runtime instructions, author facts, or expected answer change.

Preserve the raw stream outside this repository. Inspect emitted message types,
instruction expansion if present, actual reference results, final output, and
errors. Normalize installation paths only in a reviewed public record. Hash
the original prompt, fixture, and pinned runtime; distinguish the exact source
body from host-added framing. Do not publish private runtime context or assume
all messages are safe because the test passage is synthetic.

This is an instrumentation check, not a controlled comparison of writing quality
or a retry to obtain better prose. Preserve any observed editorial defects. If
the stream does not expose expansion, report exposure as unverified; do not
invent a successful activation or immediately tune Sopa against the response.

## Explicit-invocation control

After the replay probe, if only command parsing is visible, run one fresh control
that explicitly requests the model's `Skill` tool for `sopa:sopa`. Pass the same
AE01 writing request as the skill arguments, preserving the earlier wrapper after
its leading slash command. Keep runtime, tool restrictions, and measurement setup
unchanged. The control changes invocation instructions; it is not an identical
prompt or a causal comparison of writing quality.

Inspect the successful invocation result and any following instruction message.
Check whether the complete skill body, excluding frontmatter and host framing,
matches the pinned source; then inspect separate reference reads. Preserve a
failure or missing body rather than assuming tool success means full exposure.
Do not retry this control or change runtime wording to obtain a preferred edit.

## Offline trace auditor

[`audit_claude_trace.py`](../scripts/audit_claude_trace.py) reads an explicitly
supplied JSONL file and the runtime at `--source-ref`. It runs no model, sends no
requests, and changes no files. Pass `--plugin-root` when the observed POSIX
installation path differs from this checkout. Use `--skill sopa-review` for
that entry point. See `--help` for the arguments.

The report separates registered versions, parsed commands, successful invocation
results, complete body expansions, and completed reads. A successful `Skill`
result alone is insufficient. An expansion must follow the successful intended
invocation, have the expected host framing, and contain the full source body;
ordinary replayed input is excluded. Read matching removes only line-number/tab
prefixes and outer whitespace. Partial or failed reads do not count as matches.

This supports the observed Claude message framing, not every past/future client
or a cryptographic authenticity check of the supplied trace. Missing expansion
is reported as not observed. It does not determine which references this task
required, prove internal model attention, or grade editorial quality. The report
omits prompt/document bodies and outside paths; inspect metadata before sharing.
It is not a privacy scanner, and raw traces must remain outside this repository.

The [3 November observations](../docs/native-exposure-behavior-2026-11-03.md)
record both the replay probe and explicit control, including exposed instructions
without the required reference read. They do not turn this protocol into a
validated instrument for editorial quality.

## Codex rollout and returned-byte audit

[`audit_codex_trace.py`](../scripts/audit_codex_trace.py) reads an explicitly
supplied desktop/native JSONL trace with `--source-ref COMMIT`. It compares actual
tool-result text with pinned Markdown sources and reports truncated outputs and
raw spawn/result pairs when present. It ignores quoted tool names, request
arguments as source exposure, reasoning and duplicated status messages. Complete
JSON output wrappers are decoded; truncated JSON is never reconstructed.

Coverage is conservative: ordinary partial reads without verifiable offsets may
remain not_observed. Hash-verified bounded-reader receipts can establish partial
or complete coverage across chunks. Neither observation proves comprehension.
The auditor prints hashes and ranges, not document bodies; it is not a privacy
scanner. Codex exec may omit native spawn events even when a wait is emitted;
an empty reviewer list from that source alone does not establish no delegation.

Exported desktop `subAgentActivity` items can provide separate started,
interacted and completed lifecycle evidence. The auditor accepts those explicit
item records and item-notification wrappers; it does not scrape prose for them.
Repeated notification IDs are deduplicated. An interaction with the same child
remains a follow-up, and completion alone supplies neither a positive editorial
verdict nor proof of fresh context. A successful raw spawn result establishes a
launch response, not completion of the requested review.

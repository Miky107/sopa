# Harness and editorial workflow review

Checked 3 November 2026. This review concerns Sopa's portable instructions,
native adapters and evaluation evidence, not a guarantee that a model follows
every instruction. All public regression material is synthetic.

## Official contracts and resulting changes

| Official source | Relevant contract | Sopa change |
| --- | --- | --- |
| [Codex subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents) | A direct request or applicable project/skill instructions can request delegation; standalone custom roles use supported agent locations | Explicit bounded requests for two reviewers on every drafted or revised text, scaled by length; generic handoffs when optional templates are unregistered |
| [Codex skills](https://learn.chatgpt.com/docs/build-skills?product=breeze) | Discovery metadata and loaded instructions are different stages | Inspect returned instructions/reference text; do not infer exposure from discovery |
| [OpenAI plugins](https://developers.openai.com/plugins/build/plugins) | Portable manifest and supported components define installation | Keep the skills-only Codex install; do not pretend optional agent templates register themselves |
| [Claude subagents](https://code.claude.com/docs/en/sub-agents) | Plugin agents load automatically; ordinary subagents receive a focused handoff rather than the parent's conversation | Use actual scoped roles when available, pass needed criteria, keep the first reader away from evidence/rationale, await results |
| [Claude skills](https://code.claude.com/docs/en/skills) | Linked resources load progressively; forked task execution has separate semantics | Keep the conversational coordinator; read relevant files separately, without forking the entire writing workflow |
| [Anthropic authoring guidance](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices) | Concise instructions, shallow references, realistic evaluation and observed behavior | Reduce entry-point duplication; add conditional workflow guidance and small optional validators |

These pages were opened and relevant sections inspected. OpenAI Markdown copies
were also downloaded locally; Anthropic direct downloads returned HTTP 403, so
those sections were inspected through the web reader. No full-course or complete
provider-code audit is claimed. Documentation and installed capabilities can drift.

## Fixed failure paths

- Large concatenated reads could omit required guidance while returning success.
  Entries now request separate bounded reads and recovery of missing ranges.
  The optional reference reader provides source/chunk hashes and a continuation
  cursor. It has no dependency outside Python's standard library.
- A definition on disk could be mistaken for a reviewer. Entries explicitly
  request evidence/consistency and first-contact reader roles at the relevant
  scope, wait for returned results and fall back to self-review when unavailable, never presented as independent.
  An independent check specifically required by the user stays pending.
- Word count could incorrectly shrink the workflow scope. A short complete
  statement requested as final is still a complete document; a passage edit
  stays a passage edit.
- Unfamiliar names could precede the reason to care. Audience guidance now loads
  during substantive writing, and opening checks connect an actual problem,
  decision or result with the author's stated direction. Names require useful
  function, not invented expansions or gratuitous jargon.
- Past achievements could silently determine future identity. Direction comes
  before evidence selection; unsupported ambitions, dramatic anecdotes and
  measured impacts remain prohibited.
- A revised document could inherit stale checks or an old export. The workflow
  reopens affected checks; an optional handoff checker verifies declared file
  hashes, review scope, required independence and unresolved blockers. It does
  not authenticate the declaration, verify facts or grade writing.
- The evaluation preamble prohibited delegation even when tools were available.
  A frozen `--allow-subagents` condition now permits it and configures only the
  isolated process. Default microbenchmarks keep delegation disabled. Baseline
  reuse checks the same mode and exact frozen prompt.
- Codex's old feature toggle was replaced by `agents.enabled`. User configuration,
  credentials, models and installed custom roles are not silently rewritten.
- Native errors could discard evidence. Malformed streams, missing terminal
  events, timeouts and nonzero exits retain raw/partial traces as failures,
  without retries or provider substitution.

## Reviewer continuation tooling

Rechecked on 4 November 2026: the official
[Claude continuation contract](https://code.claude.com/docs/en/sub-agents#resume-subagents)
says a new agent invocation creates a new instance. Resuming a custom subagent
uses `SendMessage` addressed to its returned ID or name and retains its history.
The tool does not require agent teams. These are host semantics, not a guarantee
that the coordinator actually resumes the right reviewer.

The isolated Claude evaluator exposed `Agent` but omitted `SendMessage` even
when `--allow-subagents` was set. That configuration allowed launching reviewers
without the documented continuation mechanism. The opt-in now exposes both;
default microbenchmarks expose neither. No host configuration or permission mode
is changed. Earlier traces remain valid observations of their restricted tool
set, but cannot establish that the model declined an available continuation.
A new reviewer must still receive sufficient evidence when reuse is unavailable.

## Observability and limits

Claude can return an asynchronous launch receipt before a reviewer finishes.
The observer now joins typed `task_started` and `task_notification` events by
`tool_use_id`: a launch is `started`; a matching terminal notification reports
completion/failure and whether findings were observed. Quoted notifications and
notifications belonging to another call cannot complete that review. A bare
`returned` tool response is not proof of asynchronous reviewer completion.
The [0.4.37 application observation](../evals/results/application-reader-0437.json)
retains both actual handoffs and completed findings, including the unresolved
editorial weakness in the final letter.

Read-call success, returned source coverage, reviewer invocation, completion,
independent context and editorial benefit are separate observations. Full-file
coverage matches actual returned text to the frozen source. Verified chunk
receipts can establish coverage across ranges; a gap or changed source hash
cannot. Complete JSON wrappers are decoded without repairing truncated JSON.
Exact returned text is checked before line-number normalization, so literal
numbered examples are not mistaken for display prefixes. Normalization removes
one display layer and preserves source indentation and blank lines. Search hits
alone do not establish full-file exposure.

The [Codex trace auditor](../scripts/audit_codex_trace.py) accepts an explicit
rollout path and pinned source ref. It ignores request arguments as exposure,
quoted tool names, reasoning and status-message duplication. The Claude auditor
also recognizes the documented line-number forms. Both omit document bodies
from their reports; neither authenticates traces or scans them for all private
data. Raw traces remain outside this repository.

Codex exec has a known event-stream limitation: spawn activity can be absent
while a wait and final claim remain visible. The public
[upstream report](https://github.com/openai/codex/issues/34919) describes the same
shape observed locally. This is corroborating issue evidence, not a provider
guarantee. A wait-only record does not establish reviewer execution or its absence.
Sopa reports delegation unverified from that source; a supplied fuller rollout
can support a stronger conclusion. No speculative host patch or private-history
scan is part of the plugin.

## Validation

### Public web permissions and retrieval

Claude's [CLI reference](https://code.claude.com/docs/en/cli-reference)
distinguishes tool availability (`--tools`) from process-level permission
grants (`--allowedTools`). Its [permission rules](https://code.claude.com/docs/en/permissions)
support exact-host WebFetch grants. The requirements probe offers an explicit
`--allow-public-web` opt-in for its fixed public hosts plus WebSearch, while
retaining restricted file access and leaving host configuration unchanged.

The [0.4.39 observation](../evals/results/public-requirements-allowed-0439.json)
returned one fetched page summary, one unread PDF and one certificate failure
followed by search results. The model disclosed unavailable original content.
The PDF read was denied outside the workspace; its requested path also differed
from the returned path. Neither failure was bypassed. The fetched summary's
writing requirements matched a separate primary-page inspection, but its
navigation-cycle claim was not corroborated by that view. The model left the
cycle unverified. Tool-generated summaries still require source checking.

The run invoked the skill but read no references, and exceeded the requested
total and per-source caps. Its successful process exit proves neither complete
retrieval nor instruction adherence. Raw records remain local; the public record
retains hashes, measured counts and reviewed observations without host context.

### Workflow checks

The [final workflow packet](../evals/fixtures/final-workflow-packet.json) exercises
direction preservation, unfamiliar labels, unsupported outcomes, actual reviewer
events, and mandatory independence under a delegation prohibition. Unit tests
cover truncated source exposure, missing/failed reviewer results, current agent
toggles, preserved partial failures, stale draft/export hashes, path escapes,
bounded Unicode chunks and executable standalone archives.

The [reviewed run record](../evals/results/harness-review-2026-11-03.json.gz)
retains synthetic prompts, responses, source/runner hashes, covered references
and observed reviewer metadata, including unsuccessful development observations.
It deliberately excludes raw host context. The completed release observation
and its limitations are summarized in [validation](validation.md).

These checks do not measure human attention, acceptance probability, naturalness,
source authorship, a population of committee readers or general editorial
superiority. A model reviewer is diagnostic feedback; an artifact still needs
the author's review and any actual venue or rendering checks.

## Lifecycle check follow-up

The [hook feasibility review](hook-feasibility.md) checks current official
contracts and two native Stop correction runs. One response remains over its
cap after the bounded retry. No automatic hook is installed, and no pre-display
enforcement or native Codex hook result is claimed.

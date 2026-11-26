# Evaluations

- [Editorial context 0.5.0](../docs/editorial-context-050.md): twelve paired
  same-model development cases, four continued-session pairs and requested-tool
  probes, with actual traces and explicit limits on quality claims.
- [scenarios.md](scenarios.md): editorial acceptance matrix, not a passed suite.
- [coverage.json](coverage.json): exact scenario-to-fixture design mapping;
  [check_eval_coverage.py](../scripts/check_eval_coverage.py) checks its integrity.
- [workflow-protocol.md](workflow-protocol.md): acceptance procedures; see the
  [consolidation review](../docs/consolidation-review-2026-11-03.md) for the
  bounded native, export and long-session observations actually completed.
- [fixtures/](fixtures): synthetic packets; only packets with a `cases` list
  run through the comparison harness.
- [results/](results): retained evidence, including failed and incomplete runs.
- [Trajectory diagnostics](../docs/trajectory-review-2026-11-09.md): supplied-history
  probes for rejected drafts and poster scope, including a targeted routing repair;
  no demonstrated reduction in author rounds.
- [Trajectory repairs](../docs/trajectory-repair-2026-11-09.md): actual resumed
  writing sessions, retained intermediate defects and comparisons in both orders;
  bounded model evidence, not human acceptance.

## Actual revision sessions

[run_revision_sessions.py](../scripts/run_revision_sessions.py) runs the fictional
[revision workspace](fixtures/revision-session-workspace.json) as actual native
Codex conversations. Each session keeps one temporary workspace and resumes the
exact returned session UUID. Follow-ups receive the model's real prior answers,
not an assessor's reconstruction of them.

```sh
python3 scripts/run_revision_sessions.py evals/fixtures/revision-session-workspace.json \
  --model gpt-6.1-sol --out /tmp/sopa-revisions/new-run
```

Use `--runtime /path/to/frozen/runtime` to compare a pinned source snapshot.
Output directories cannot be reused or overwritten. The run retains its packet,
runtime, runner, native commands, inputs, complete outputs, session identities,
source exposure and per-field counts. Provider, protocol, identity or workspace
mutation failures stop the sequence and retain available evidence. A completed
run reports execution only; inspect count results and judge content separately.

Web and delegation are disabled, the workspace is read-only, and user
configuration and rules are ignored. Native session persistence is needed for
continuation; synthetic logs remain in the client's normal session storage.
The fixed feedback is not a human author's response, and these runs do not
establish acceptance, general reliability or a reduction in real correction rounds.

## With/without comparison

[run_evals.py](../scripts/run_evals.py) gives each case to two fresh sessions
using the same model and request. The Sopa arm activates the main or review skill;
the baseline has no Sopa runtime. A model judge sees the anonymous responses in
both orders. A side wins a dimension only when both judgments agree. An explicit
tie, an order disagreement, a failed subject, a failed judge, a missing judgment,
a provenance mismatch, and an unrun case remain separate categories.

```bash
python3 scripts/run_evals.py list
python3 scripts/run_evals.py run --out /tmp/sopa-evals/new-run --jobs 3
python3 scripts/run_evals.py judge --out /tmp/sopa-evals/new-run --jobs 3
python3 scripts/run_evals.py report --out /tmp/sopa-evals/new-run
python3 scripts/run_evals.py run --ref v0.4.26 --out /tmp/sopa-evals/new-old-runtime
python3 scripts/run_evals.py archive /tmp/sopa-evals/new-run --full --output /tmp/new-evidence.json
```

`run` and `judge` return nonzero on incomplete/invalid work. Resume skips only
compatible successful records and retains replaced attempts. Reports show the
valid-pair denominator; a diagnostic report is not a release pass. If judging
starts before generation finishes, run `judge` again after generation completes.
Do not run concurrent judges against the same output directory.

Reports and archives separately count `subject_records` by arm and
`judge_records` by presentation order. `completed` describes an available
successful record, not prose quality or validated comparison provenance.
`not_run` means no record exists; that arm or order may not have been requested.
The existing `coverage`, `cases` and `complete` fields still describe paired,
provenance-checked comparisons. A Sopa-only run can therefore have every subject
completed and zero valid pairs. Mean response lengths retain the valid-pair
scope; deterministic count checks also cover available unpaired responses.

Schema-v2 runs freeze cases, prompts' hashes, runtime files and hashes, model,
client, and configured budget. Configuration drift requires a new output
directory. Judge configuration and input hashes prevent stale verdict reuse.
Legacy runs without frozen cases are audit-only, not silently rejudged with
today's fixtures. New runs also freeze logical prompts, executing Python sources
and runner digest, and record the available client version. Historical archives
without those fields do not inherit this provenance retroactively.

Use `--baseline-from /path/to/prior-run` to reuse a verified frozen baseline.
Compatibility checks include case, prompt, model, client and budget, not just
filename. Do not copy response directories manually. Reused generation cost and
newly incurred cost are reported separately from judgment and archived-attempt
costs. Unknown provider charges remain null, rather than zero. No cost field is
an independent billing reconciliation. Use an output ending in `.json.gz` for a
losslessly compressed full archive; original internal records remain intact.

## Count acceptance gate

A completed provider call or a complete paired comparison is not acceptance of
its output. Use the separate read-only gate for declared length constraints:

```bash
python3 scripts/run_evals.py check-counts --out /tmp/sopa-evals/run --conditions sopa
python3 scripts/run_evals.py check-counts packet:CASE --out /tmp/sopa-evals/run --conditions sopa baseline
```

The command prints JSON and exits zero only when every selected response passes
all its frozen `count_checks`. Without `--conditions`, both Sopa and baseline
are required. Case and packet selectors refer to the saved run, not today's
fixtures. Unknown selectors and unverifiable snapshots fail. Empty case sets,
missing responses, provider errors, incompatible record provenance, absent count
configuration, failed limits and ambiguous/missing field boundaries cannot pass.
The report names these states separately. Duplicate conditions do not multiply
observations.

The gate recomputes counts from the stored final response; cached count fields,
judge estimates and the model's own word-count claims cannot certify it. It does
not mutate provider status or rewrite responses, and needs no judge or new model
call. Limits absent from fixture metadata are not inferred from natural-language
prompts. A passing gate covers only the selected declared limits and counting
conventions, not source fidelity, reader benefit, artifact layout, admission
chances or general release readiness. The regular comparison report retains its
separate meaning of complete paired evidence.

## Exposure and isolation

Claude sessions request an empty temporary working directory, no persistent
session, no settings sources, no configured MCP servers, and `--restricted` file
tools. Actual traces still report three common host-injected plugins in both
arms; this is not a completely plugin-free host experiment.
The staged runtime contains only the Claude manifest, skills and agents; docs and
evaluation material are not staged. Tools are Read/Glob/Grep and, for the Sopa
arm, Skill. New runs explicitly request the native Skill tool and retain the
actual wire prompt; a registered plugin or parsed slash command alone does not
prove instruction exposure. Stream-JSON input and replayed messages retain
host-emitted expansions where available. This is file-tool directory confinement,
**not an OS read sandbox**.
The preserved isolation probe denied an outside-file read and a symlink escape;
it is not an all-path security audit. Earlier runs did not necessarily use these
same flags and must not inherit this isolation claim retroactively.

Assessor-only fields (`evaluation_plan`, `status`, `expected`, `assessment`,
`entry_skill`, `count_checks`) are excluded from subject prompts. Case IDs remain
visible as source metadata, even when not requested as output headings. Explicit entry metadata overrides the
English routing heuristic; mixed review-and-rewrite tasks use the main skill.

Tool calls and results retain IDs for correlation. A requested read can be
completed, failed, or unknown; provider completion alone does not prove reference
exposure. A successful Grep shows only returned matches, not a full-file read;
Glob shows discovery, not contents. Neither demonstrates causal benefit from a
reference. Native-reader probes record contamination disclosure and canary
behavior separately from the general confinement probe
(`python3 scripts/probes.py isolation|reader`).

## Counts and client limits

Authored `count_checks` can bound the whole output or one uniquely delimited
field. Word counts use whitespace-separated tokens; character counts use Unicode
code points, including whitespace. Whole-output counts include headings. Missing,
reversed, or duplicated delimiters yield **unverified**, not pass. Delimiters are
excluded from a between-field count. The `after` scope counts everything after
one unique opening delimiter through the end of the response, including any
trailing notes. It does not guess a boundary when a heading is absent. These
conventions may differ from a venue's
counting rules. Most historical fixtures lack structured count metadata; a model
judge's cap estimate is not a deterministic count. Never apply an explanation-only
cap to an uncapped passage. Deterministic counts do not assess editorial quality.

Each check requires an inclusive `max` and may declare an inclusive `min`, for
example `{"scope": "whole", "unit": "words", "min": 180, "max": 230}`.
The minimum must be a nonnegative integer no greater than the maximum. Omit it
when the task specifies only a ceiling; do not invent a minimum to force longer
writing. A declared minimum detects an empty or short field even when other
output is present. Missing field boundaries still remain unverified. Readings
report `under_by` for minimum-bearing checks, and summaries keep undershoots
separate from overshoots. A count pass does not establish semantic completeness.

Optional execution-capable Claude subjects:

```bash
python3 scripts/run_evals.py run execution-count-packet --client claude \
  --model opus --allow-execution --out /tmp/sopa-execution/new
```

By default, Claude subjects have no shell tool, so they cannot execute a text
counter. `--allow-execution` exposes and allows Bash in both comparison arms,
permits local checks and temporary scratch files in the task prompt, and records
`execution_enabled` in the manifest and responses. Cross-mode response reuse is
rejected. The option is rejected for Codex rather than silently changing its
sandbox. It does not alter either client's global settings.

This is an explicit capability grant, not a filesystem or network sandbox:
the temporary working directory and prompt restrict intended use, not everything
Bash can access. Use trusted synthetic cases. Scratch files disappear after the
call; commands and tool results are retained, not arbitrary generated artifacts.
A capability flag proves neither tool use nor final-text verification. Inspect
successful tool results, the exact counted candidate and the final returned text.
The `execution-count-packet` asks for a count expressly to test this path; it does
not establish that ordinary writing requests choose it automatically.

Optional Codex invocation:

```bash
python3 scripts/run_evals.py run integrity-holdout-packet:IH01 --client codex \
  --binary /path/to/codex --model ACCOUNT_SUPPORTED_MODEL --out /tmp/sopa-codex/new
```

The Codex adapter uses an ephemeral read-only workspace, ignored user config and
rules, disabled web search and `agents.enabled=false`, and native workspace skills.
It does not alter the authentication environment or link credential files.
Supplied workspace skills are recorded separately from observed plugin inventory;
inherited host skills remain unverified. It does **not** test
marketplace installation or native reader-agent registration. Reads are not
directory-confined as with Claude's restricted file tools. Raw Codex events are
retained. Returned complete reference bytes and hash-verified bounded chunks are
compared with the frozen source, separately from read-call success. `--budget` is metadata for
Codex, not an enforced dollar cap; `--effort` is rejected for this adapter rather
than silently ignored. Historical November 3 attempts failed on unavailable
models. A later explicit `gpt-6.1-sol` selection completed; these are different
attempts, not a silent fallback. The optional judge also supports `--client codex`
with a native output schema. Malformed judge responses and their charges remain
retained as failures.

For exported desktop `read_thread` snapshots, pass each turn's `items` to
`codex_visible_outputs` before matching pinned sources. Completed successful
`commandExecution` items expose `output.text`; user messages, agent claims,
reasoning, running commands and failed commands do not count as these reads.
Snapshot truncation remains explicit. A complete source still visibly present
can match; omitted content is never reconstructed. Keep parent and reviewer
outputs separate and compare against the final revision, not an earlier draft.
These observations establish returned content, not context isolation or review
quality. Initial inline reviewer handoffs may be absent from desktop snapshots.

## Complete-document and delegation checks

Count-check definitions are validated while loading fixtures, before provider
dispatch: `max` is a nonnegative integer, units and scopes are known, and field
delimiters are nonempty and distinct where required. Unknown fields such as
`max_words` are errors, not ignored metadata. If counting nevertheless fails
after generation, the response, incurred cost and raw stream remain in the
record with an unverified count error; the record cannot be used as a valid
subject response. A successful provider call is separate from a valid evaluation.

The [six-chapter protocol](workflow-protocol.md#recorded-0439-run) uses a
standalone workspace fixture and four actual native turns, separate from
`run_evals.py` packet cases. Its retained observation verifies cross-file source
correction and scoped edits on a 9,352-word report. Do not count it as compaction,
independent delegation or human readability evidence.

The public-requirements exercise needs live tools and must not run under the
offline comparison preamble. Use `python3 scripts/probes.py requirements --model
sonnet --output /absolute/path/outside-the-repo/result.json`. This explicitly
exposes WebSearch/WebFetch in a fresh restricted Claude session with a USD 1
budget and 240-second timeout. Exposure does not grant permission: the host may
deny these calls. Exit zero reports provider completion, not successful retrieval.
It preserves native failures and tool results;
inspect retrieval, cycle and scope before treating any stated rule as verified.
Keep the raw output outside the repository because it includes host context.

Add `--allow-public-web` to grant WebSearch and WebFetch for the fixture's
three exact source hosts in that process. This opt-in retains `--restricted`;
it changes no global settings and grants no additional file access. Redirects
to other hosts and downloaded PDFs outside the workspace can still fail.
The default invocation retains the ungranted-access exercise. The flag is
rejected for other probes. The [reviewed live run](results/public-requirements-allowed-0439.json)
records partial retrieval, missing reference reads and failed word caps;
it is not a successful end-to-end research check.

A separate [0.4.60 native Codex observation](results/public-requirements-codex-0460-assessment.json)
uses installed skills copied to an isolated read-only workspace and live web
enabled only in process arguments. Its archive retains the controller and exact
runtime. It reads three relevant references and meets all output caps, while
two requested PDFs remain inaccessible. Native web metadata is not full source
exposure. This custom diagnostic does not change the offline runner defaults
or add Codex support to the Claude-only requirements probe above.

`--allow-subagents` enables native delegation for an isolated subject run, adds
Claude's Agent tool, and sets Codex's current `agents.enabled` option. It also
replaces the default no-delegation preamble with explicit permission. The flag
is frozen in manifest, prompts and response provenance; enabled and disabled
runs cannot share baselines. No home configuration or custom agent files change.

For Claude reviewer follow-ups, also pass `--persist-claude-session`. The default
`--no-session-persistence` can leave a completed subagent without the transcript
needed to resume it: a matched native probe failed without persistence and
recovered the prior context when persistence was enabled. This option retains
Claude's native session transcripts in its normal local storage; the temporary
workspace is still removed, and the runner does not copy those transcripts into
the archive. It changes no global setting or tool permission. Use synthetic
material or explicitly authorized diagnostic inputs. The mode is frozen in the
manifest and response records, and cached responses cannot cross this boundary.
It is rejected for Codex; use `--persist-codex-session` for that client.

The [CLI reference](https://code.claude.com/docs/en/cli-reference) documents the
retention flag, and [subagent guidance](https://code.claude.com/docs/en/sub-agents)
describes continuation from stored transcripts. Persistence enables the host
capability; it does not guarantee that the writer requests a necessary follow-up
or supplies the right final draft and evidence.

The [final workflow packet](fixtures/final-workflow-packet.json) exercises a
complete capped application and mandatory independence with unavailable agents.
It uses wholly synthetic material. Run a new directory for each configuration:

```sh
python3 scripts/run_evals.py run final-workflow-packet:FW01 --client claude \
  --model opus --allow-subagents --persist-claude-session \
  --conditions sopa --out /tmp/sopa-final-claude
python3 scripts/run_evals.py run final-workflow-packet:FW02 --client codex \
  --model ACCOUNT_SUPPORTED_MODEL --conditions sopa --out /tmp/sopa-self-review
```

Source coverage reports returned bytes, not attention or compliance. Reviewer
observations require actual invocation events and correlated results, not a role
definition or final claim. A returned call still does not certify independent
context or completion of every editorial check. Wait-only Codex exec events are
not reviewer invocations: some native versions omit spawn events from that
stream. Missing events therefore leave delegation unverified, not disproved.
Use an explicitly supplied fuller rollout with the offline auditor where available;
never scan unrelated conversations to reconstruct a result.

Malformed JSON streams, missing result events, timeouts and nonzero exits preserve
raw/partial events and diagnostics as failures. No automatic retry or provider
fallback hides them. Raw traces may contain host context and source bodies even
for synthetic tasks; review metadata before sharing. The current evidence and
remaining limitations are recorded in [harness review](../docs/harness-review.md).

## Interpretation

These are diagnostic synthetic model responses, not human comprehension,
naturalness, admission success, export integrity, or general superiority evidence.
Review severe failures and baseline wins against the exact request. Repeated
frozen comparisons, held-out cases, ablations, and blinded human evaluation have
different purposes and must not substitute for one another. See the
[comparison report](../docs/baseline-comparison-2026-11-03.md) for recorded outcomes
and the [closure ledger](../docs/review-closure-2026-11-03.md) for remaining gates.

The packet named `integrity-holdout-packet` includes an exact instructional
example in IH02. Treat it as developmental controls, not a fully independent
unseen holdout. Do not relabel its frozen historical evidence or count its
example overlap as generalization evidence.

The shared offline preamble permits reading available skill instructions and
references while forbidding additional document evidence. This clarification
applies equally to baseline/Sopa and delegated/non-delegated conditions; it
changes no tool permission. The
[guidance-access observations](results/guidance-access-0440.json) retain two
Claude responses: reference loading remained incomplete and both caps failed.
Do not compare historical prompt hashes as though the preamble were unchanged.

Run `python3 scripts/probes.py counting --model sonnet --output FILE` to
observe native review with Bash available and `Bash(wc -w)` explicitly allowed.
This separate capability probe leaves the comparison harness unchanged. It
retains tool results and measures the complete final response independently;
provider success is separate from cap compliance. The
[initial observations](results/counting-capability-0440.json) include a successful
102-word count followed by delivery of the same over-limit text. Permission
rules are not an OS sandbox, and available tools do not prove their use.

## Retaining a Codex diagnostic session

Codex subjects remain ephemeral by default. For a synthetic trace investigation,
`run --client codex --persist-codex-session` omits `--ephemeral`, allowing Codex
to retain its own session files under its normal session storage. This is an
explicit opt-in: prompts and responses may remain there after the temporary
workspace is deleted. It does not change user configuration, authentication,
read-only sandboxing, agent enablement or the default behavior of judges.
The flag is rejected for Claude. The manifest and response record freeze the
requested mode; resume and baseline reuse reject a mode mismatch in either
direction. Existing records without this field mean the original ephemeral mode.

The [official CLI reference](https://learn.chatgpt.com/docs/developer-commands?surface=cli)
and installed CLI help describe `--ephemeral` as suppressing session rollout
persistence. Omitting it is not proof that a particular reviewer ran or received
the final draft. Use the `thread.started` ID from the raw exec events to locate
the saved session and inspect actual lifecycle/child records separately. The
runner neither scans unrelated sessions nor automatically copies host session
logs into evaluation archives. Preserve only the relevant diagnostic evidence,
with provenance and any unreadable/encrypted payload limits stated explicitly.

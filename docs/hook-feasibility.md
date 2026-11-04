# Deterministic checks and host lifecycle hooks

Checked 4 November 2026. Sopa currently installs no lifecycle hook. This design
review does not change that installation or claim word-limit enforcement.

## Official contracts

[Codex hooks](https://learn.chatgpt.com/docs/hooks) provide a Stop event with the
latest assistant message and an indication of hook-triggered continuation. A
blocking decision asks the agent to continue; it is not a rejection of the
completed turn. Non-managed hooks require review and trust. These semantics
support bounded correction, not an assumed pre-display output filter.

[OpenAI plugin packaging](https://developers.openai.com/plugins/build/plugins)
supports hooks in manually installed desktop plugins, but excludes plugins
containing them from the public directory. Scripts must exist in the execution
environment; web installation does not deploy them. Adding a default hook would
therefore change both installation and distribution expectations.

[Claude hooks](https://code.claude.com/docs/en/hooks) expose the final message at
Stop and support requesting continuation. Skill-defined hooks can remain active
for subsequent session turns. A skill invocation alone is therefore an
insufficient boundary for a document-specific cap. Loop protection does not
establish that the final response meets the requirement.

## Native observation

The [retained probe](../evals/results/stop-cap-native-probe.json.gz) ran two
synthetic critiques with an unchanged 0.4.48 runtime in separate Claude processes.
An explicitly supplied settings file registered a temporary Stop command. Each
command counted whitespace-separated words in the latest response and requested
at most one correction. No persistent configuration or trust record was edited.

| Case | Cap | First response | After correction | Result |
| --- | ---: | ---: | ---: | --- |
| Technical proposal opening | 120 | 164 | 120 | Meets cap |
| Application opening review | 180 | 224 | 187 | Still exceeds cap |

Both processes exited successfully. That is not two passing checks. Both initial
responses remain in the message stream; only the terminal result holds the
revised response. The second response retains a weak attribution objection and
claims no regressions despite lacking the previous draft. A counter does not
validate those judgments. This is no native Codex or graphical-client test.

## Decision and remaining implementation requirements

Keep automatic Stop hooks out of the default plugin. A future optional local
adapter must first demonstrate all of the following:

- Explicit task, revision and limit scope, with expiry on a new task. Do not
  infer a universal cap from a number appearing in arbitrary document content.
- The same counting conventions as the actual requirement, including separately
  capped fields. Do not count surrounding review notes as a document body.
- Bounded retries and an explicit failed or unverified result on exhaustion,
  missing text or hook failure. Never silently accept a failed count.
- Verification of the delivered text or artifact, not merely a prior candidate.
  Preserve content and authorial intent during any shortening.
- Host-specific trust and lifecycle validation, plus a usable portable path when
  hooks are absent. Installation must not change unrelated turns or settings.

For a caller requiring strict machine-enforced limits, the caller must validate
the final candidate and withhold acceptance on failure. A streaming conversational
Stop hook alone has not demonstrated that boundary. Sopa's optional
handoff checker measures file limits when invoked, including a text-only mode
that needs no review record; it does not intercept all responses. These are distinct capabilities, and neither certifies writing
quality.

## Optional local checked-text output

The text checker now offers `--emit-checked-text`: it returns the measured byte
snapshot on stdout only after every declared limit passes, and sends its report
to stderr. Failed, unverified and malformed inputs emit no source text. A local
consumer must check the exit code and use those exact bytes. This establishes a
bounded length-acceptance path when explicitly used; it does not intercept a
host conversation or prove that a model chose to run it. No hook or persistent
host setting is installed. See the [usage contract](../skills/sopa/references/handoff-record.md).

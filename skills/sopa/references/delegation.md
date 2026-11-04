# Optional specialists

Respect the host's delegation rules and the requested depth. Roles describe jobs;
they need not be separate agents. Never change model settings, permissions, or
multi-agent configuration to make the workflow work. A web skill does not install
Claude or Codex native agent definitions.

| Role | Input | Output and boundary |
| --- | --- | --- |
| Requirements researcher | Public target, cycle/article type, official links | Sourced rules, conflicts, unknowns; no private author history needed |
| Evidence auditor | Relevant sources and material claims | Support, attribution, scope, and citation findings; no invented results |
| Developmental editor | Brief, selected material, voice, draft | Purpose, structure, argument or narrative changes; usually the coordinator |
| Skeptical reader | Draft, brief/prompt, audience context | Recalled point, objections, comprehension problems; no writer rationale |
| Consistency reviewer | Current sections/documents, claims, requirements | Contradictions, omissions, duplicated work; coordinator pass |
| Format verifier | Final source/export and format rules | Observed layout and extraction checks; needs actual tools |

Only requirements, evidence, and skeptical-reader roles have native wrappers.
Academic method and narrative continuity are profile-specific review lenses, not
extra agents automatically spawned for every task. A factual audit is irrelevant
to intentionally invented scenes unless they make real-world assertions.

Handoff: role/question, brief/profile, current revision, allowed source paths and
status, necessary reference content or readable absolute path, constraints, actual
tool availability, and expected result. Do not assume loaded skills or chat
history are inherited. Keep the first reader free of author rationale and previous
scores where possible; disclose when this is not achieved.

For the skeptical reader, distinguish domain/subdomain knowledge from local
project/person knowledge using [audience.md](audience.md). Put the reader-facing
text in the handoff itself, or name only the draft file: the Claude wrapper can
read but not search, and the Codex wrapper is restricted by instruction only, so
never point it at `.sopa/` or a folder that holds notes. No browsing or source
rescue until the coordinator evaluates the reported dependency. Ask where
rereading is needed and why; "nothing material" is an acceptable answer. A model
is not a human-reader sample.

Reviewers return findings without writing shared drafts, contacting others, or
recursively delegating. The coordinator evaluates evidence rather than counting
votes. Use one writer for shared files. Parallelize genuinely independent passes
only if useful and permitted; drafting depends on the brief/support, and final
format checks depend on a stable export. Without agents, identify self-review
passes honestly. More agents are not an accuracy guarantee.

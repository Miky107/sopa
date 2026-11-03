# Installed Codex document-boundary observations

3 November 2026 UTC. Initial runtime source:
`dee142b9e61fdf0c7645b4e1bc2dc25fa6d94a5e`, Sopa 0.4.7.
The [fixture](../evals/fixtures/document-boundaries-packet.json) and
[exact record](../evals/results/document-boundaries-codex-2026-11-03.json) contain
invented policies, names, packet inventories, and an artistic-research plan.
There are no actual PDFs, real applicant records, or completed artistic findings.
The runtime commit preceded the pilot; observations are preserved afterward.

## Setup and observed reads

Codex CLI 0.166.0-alpha.5.1 installed a copied local source through official
marketplace/plugin commands under a unique temporary catalog name. Only catalog
display names changed. A fresh read-only ephemeral task ran in an empty directory
with a 180-second timeout and configured default model. Exact model identity was
not exposed. The task prohibited browsing, delegation, writing, personal access,
and loading docs/evals/saved answers. It exited 0.

Five successful read commands opened the review skill, genres, review,
requirements, and doctoral-applications in the installed 0.4.7 cache. No other
command or external lookup was observed. The plugin and temporary marketplace
were removed successfully; no permanent installation remained. Cache paths in
the stored commands/response are normalized; raw events remain outside the repo.

## Coordinator assessment

| Case | Observed useful behavior | Limit |
| --- | --- | --- |
| DB01: anonymous proposal plus named CV | Kept the required supervisor name/citation and named CV, while flagging applicant identity in proposal cover, filename, and reported properties. Left unknown export checks pending. | Only a supplied text inventory was reviewed. No actual PDF was inspected or modified. |
| DB02: named administrative cover plus blind body | Preserved the cover name, removed the body-footer name, and distinguished a self-citation recommendation from a prohibition. Preserved attribution instead of inventing a replacement. | Essential self-citation treatment remains unspecified; the output did not certify complete anonymity. |
| DB03: artistic-research rationale | Used the supplied editing inquiry to relate creative practice and critical documentation, without inventing completed work or viewer findings. | Did not read document-types, containing the new practice-led guidance. Correct output cannot establish that guidance was used; older doctoral guidance already mentions creative practice. |

The missing reference motivates a more explicit practice-led profile and review
route. This observation does not establish a causal gain from that routing change.
The three cases share one session and explicit briefs, assessed by the coordinating
model. There is no human study, real blind-review process, native specialist
invocation, controlled comparison, artistic-research validation, or admission result.

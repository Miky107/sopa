# Writing case state and provenance

Work in the author's workspace; conversation-only work is valid. When
persistence helps, keep a small `.sopa/` case record beside the author's drafts,
moving nothing and storing references rather than copies. Sopa has no global
profile, cross-case memory, telemetry, embeddings, or hosted service, yet the
host model still reads local files, so never call it local-only AI. Case data
stays outside the plugin, as required by the entry skill's commitments.

## Logical records, only as needed

| Record | Fields |
| --- | --- |
| Brief | Case ID, author/project, purpose, audience, genre, language, target/cycle if any, edit depth, length/format, invariant intent, current revision |
| Requirements R | Rule, scope, mandatory/preferred/inferred, source locator/version, accessed date, verification state, check |
| Evidence E | Supported fact, original locator/version, event/access dates, attribution, limitations, status, sensitivity |
| Claim C | Assertion, factual/reflection/future/interpretation type, E IDs, support state, R IDs when relevant, document + passage |
| Creative constraints | Point of view, canon, timeline, world constraints, intended effects, authorized invention scope |
| Outline | Central question/claim/request/narrative purpose, paragraph/section functions, selected support, space allocation |
| Feedback F | Source/reviewer, revision, anchored passage, comment/interpretation, issue, severity, confidence, disposition, repair |
| Export | Revision, path, format, checks actually performed, check time, pending checks, readiness |

Use Markdown tables or structured data; a copyedit rarely needs any. Never mix
identities or private sources across cases, which would leak one author's
material into another's. On resume, re-identify the current brief and files
rather than trusting stale conversation. The author can correct or delete any
record.

## Change and invalidation

Changed target/prompt/profile → revisit requirements and criteria. Changed source
→ revisit dependent claims. Changed draft → stale findings until compared with
the new revision. Changed export → repeat affected layout/limit checks. Reordered
paragraphs do not prove a comment is resolved. Preserve original intent for
semantic comparison; explicit author changes can legitimately update it.

Record an actual revision or hash, else an explicit version. Never invent a hash
or timestamp: it would attest a check that never happened. Without storage, hand
off the brief, version, source status, open findings, and next step.

## Synthetic example

A log says a team surveyed six sites and the author designed the sampling sheet.
C-01 (the author designed the sheet) is supported; C-02 (the author ran the
survey alone) is not. A passage may use C-01 without borrowing C-02's scope, and
goes stale if the log changes.

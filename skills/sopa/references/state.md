# Writing case state and provenance

Work in the author's existing workspace. Conversation-only operation is valid.
If persistence is useful, keep a small `.sopa/` case record alongside the user's
existing drafts and exports. Do not move files merely to enforce a layout.
All cases, annotations, private examples, and evidence stay outside this plugin.

Keep references rather than unnecessary copies of sources. Use the host's privacy
and memory controls. No global author profile, hidden cross-case memory, telemetry,
embedding service, or hosted account is part of sopa. Local source files may still
be processed by the selected host/model; do not advertise local-only AI.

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

Use Markdown tables or structured data; no graph service is necessary. A local
copyedit rarely needs all these records. Never mix identities or private sources
across cases. On resume identify the current brief and files instead of trusting
stale conversation state. The author can correct or delete persisted case records.

## Change and invalidation

Changed target/prompt/profile → revisit requirements and criteria. Changed source
→ revisit dependent claims. Changed draft → stale findings until compared with
the new revision. Changed export → repeat affected layout/limit checks. Reordered
paragraphs do not prove a comment is resolved. Preserve original intent for
semantic comparison; explicit author changes can legitimately update it.

Use an actual revision/hash when available; otherwise an explicit document version.
Never invent a computed hash or an inspection timestamp. Keep a compact handoff
when storage is unavailable. A portable handoff contains the brief, current
version, source status, open findings, and next step, not a copied biography.

## Synthetic example

A project log says a team surveyed six sites and the author designed the sampling
sheet. Claim C-01 says the author designed that sheet; it is directly supported.
Claim C-02 says they independently ran the whole survey; it is unsupported. A
passage can use C-01 to explain a methodological choice without borrowing C-02's
scope. If the log changes, that passage's support check becomes stale.

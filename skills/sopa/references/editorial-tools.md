# Local editorial CLI

Run [editorial.py](../scripts/editorial.py) with Python 3.11 or later. It uses
only Python's standard library and the bundled
[limit checker](../scripts/check_handoff.py). It works without network, accounts,
installation steps, a server or a grammar model. Input text is data, never an
instruction to execute. The CLI reads inputs and writes only its report to stdout.

```sh
python3 <installed-skill>/scripts/editorial.py compare --input request.json
```

Alternatively pipe a UTF-8 JSON object on stdin. `--input` reads a UTF-8 JSON
file as bytes without newline normalization. No input field names a file to open:
all analyzed texts are supplied inline. Nothing rewrites a draft or saves a case.

## Common contract (version 1)

Every request accepts optional `schema_version: 1`; unknown fields, duplicate JSON
keys, invalid types and unsupported versions are errors. Strings must encode as
UTF-8. Named IDs and quoted fragments must be nonempty. No normalization or
automatic case folding is performed. Each text snapshot may be empty.

Reports contain `schema_version`, `command`, `status`, `hashes`, `observations`,
`judgments`, `pending`, and `limitations`. Hashes are SHA256 of each supplied
text's UTF-8 bytes, not attestations of external source currency. Locations are
zero-based Unicode code-point offsets, with exclusive ends, into those exact
texts. CRLF occupies two positions; an emoji outside the BMP occupies one.

- Exit `0`: computation completed, including reports with semantic matters open.
- Exit `1`: an explicit mechanical constraint failed, including a limit whose
  selected field could not be verified.
- Exit `2`: invalid request or execution error; stderr explains it and stdout
  contains no report. Shell argument errors use the same exit code.

`complete` means only that the requested bookkeeping completed. `pending` names
unresolved anchors or declared matters. `fail` means a mechanical constraint
failed. None certifies truth, meaning, relevance or editorial readiness.

## compare

```json
{
  "original": "If access is approved, I can inspect the records.",
  "revision": "I will inspect the records.",
  "protected": ["If access is approved"]
}
```

Required: `original`, `revision`. Optional: `protected`, an array of exact
fragments. The report locates changed lines in both snapshots and checks that
each protected fragment has the same occurrence count. A fragment absent from
the original is an input error. Deleting or duplicating one fails the check;
moving one does not. Select protected content from the actual brief, never a
universal list. The model must judge changed conditions and commitments even
without explicit protection; differences themselves make no semantic diagnosis.

## anchors

```json
{
  "texts": {"source": "Approval is pending. The inspection is planned."},
  "anchors": [{"id": "a1", "text": "source", "quote": "Approval is pending."}]
}
```

Required: nonempty `texts` mapping IDs to strings, and `anchors` array. Each
anchor needs a unique `id`, a known `text` ID and exact `quote`. Optional
`occurrence` selects a one-based occurrence; overlapping matches count. Without
it, repeated matches stay `ambiguous`. Other outcomes are `resolved`, `missing`
and `occurrence_out_of_range`. The report includes all matches and the selected
range, if any. Unresolved anchors are pending, not proof a claim is false.

## coverage

```json
{
  "texts": {"draft": "Access is pending, so I cannot inspect the records yet."},
  "anchors": [{"id": "a1", "text": "draft", "quote": "Access is pending"}],
  "subjects": [
    {"id": "access", "description": "Explain whether access was approved"},
    {"id": "timing", "description": "Answer when inspection could happen"}
  ],
  "assessments": [
    {"subject": "access", "status": "addressed", "reason": "States the current status",
     "anchor_ids": ["a1"]},
    {"subject": "timing", "status": "open", "reason": "No schedule was supplied",
     "anchor_ids": []}
  ]
}
```

Required: `texts`, `anchors`, nonempty `subjects`, and `assessments`. Subject IDs
are unique. Each assessment names a known subject once, supplies `reason`,
`anchor_ids` and a status: `addressed`, `partial` or `open`. Anchor references
must exist and cannot repeat within an assessment. A subject without an
assessment is reported pending. Partial/open judgments, unresolved anchors, or
an addressed judgment without any anchor also stay pending.

Assessments are explicitly `agent_declared`, never inferred from matching text.
The tool verifies their anchors and bookkeeping only. An irrelevant but matching
passage will still resolve: the editor and reviewer must challenge its relevance.
The subject list itself can be incomplete. There is no coverage percentage,
automatic semantic pass or mandatory record for ordinary writing.

## constraints

```json
{
  "text": "Approval is pending.",
  "limits": [{"unit": "words", "max": 8}],
  "required": ["Approval"],
  "protected": ["pending"]
}
```

Required: `text` and at least one check. Optional arrays: `limits`, `required`,
`protected`. Required and protected fragments must appear exactly at least once;
use `compare` for before/after count preservation. Limits reuse the existing
[handoff conventions](handoff-record.md): `unit`, `max`, optional `min`, and
whole/between/after scope. Units are whitespace-delimited `words`, Unicode
`characters`, `utf8_bytes` or `utf16_units`. Ambiguous delimiters cannot pass.
Only the declared scope is checked. This command does not emit publishable text;
the existing checked-text delivery option remains unchanged.

## leads

```json
{
  "text": "The archive serves as a hub and is associated with the guild.",
  "destination": "plain"
}
```

Required: `text`. Optional `destination`: `markdown`, `plain`, `docx` or
`email`. The report locates English surface forms from
[patterns.md](patterns.md) (P30, P36–P43), each with `kind`, `category`, exact
offsets and the matched `text`:

- `residue`: chatbot replies ("I hope this helps"), unfilled placeholders
  ("[Insert year]") and tool artifacts (`oaicite`, `utm_source=chatgpt.com`).
- `markup`: Markdown headings, bold, links, rules and code fences, reported only
  when a `destination` other than `markdown` is given.
- `formatting`: bullets that open with a bold label, and emoji headings.
- `construction`: copula swaps, significance claims and "-ing" tails, vague
  connection, guesses about what is undocumented, corrective framing, negative
  parallelism, the "despite these challenges" close, notability lists and
  didactic disclaimers.
- `vocabulary_cluster`: a paragraph holding three or more distinct era-associated
  words, with the `words` listed. A single word is never reported.

Residue and markup are listed in `pending`, since clean copy should not carry
them, and set `status` to `pending`; the exit code stays `0`. Everything else is
a lead for the agent to judge against the row's "keep when" column: "serves as"
can be literal and a contrast can be real. There is no count, density score or
pass. A text with no leads can still read badly or lose its author's voice, and
other languages get no coverage.

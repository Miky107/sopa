# Optional handoff record and checker

Use this when keeping or checking a local handoff record. Ordinary prose
delivery needs no JSON record. Editorial review stays in
[workflow.md](workflow.md); this helper checks declarations, not writing quality.

## Check text limits without a review record

For a UTF-8 text file with a whole-source cap, run:

```sh
python <installed-skill>/scripts/check_handoff.py --text draft.txt --max-words 200
```

For a length range, multiple limits or separately capped fields, use `--limits limits.json`
instead of `--max-words`. The file contains a nonempty JSON array of the length
limit objects described below. This mode needs no review declarations. It
returns the source SHA256, measured counts and pass, fail or unverified status;
only pass exits zero. A pass certifies these counts only, never readiness.
Measure the final saved candidate after revisions. Missing or ambiguous fields,
unreadable text and invalid declarations cannot pass. This is a source-text
check, not a PDF/Word reader, automatic hook or replacement for venue rules.

## Emit only text that passes its length checks

For an explicit local delivery step, add `--emit-checked-text` to `--text`:

```sh
python <installed-skill>/scripts/check_handoff.py --text draft.txt --max-words 200 --emit-checked-text
```

On pass, stdout contains the exact measured source bytes, with no added newline
or JSON. The JSON report goes to stderr. On failed or unverified limits, stdout
is empty and the exit status is nonzero. Invalid input also exits nonzero without
emitting source text. The helper reads once, measures and emits that same byte
snapshot; it never shortens, normalizes or rewrites the source.

A consuming program must capture stdout and require exit status zero before
accepting it. Do not combine stderr with the document, redirect output over the
input, or treat an empty output file as acceptance. If the consumer changes the
text, it must check that new text again. With field limits, the full source is
emitted unchanged; only the declared fields are certified by those checks.

This option validates length only, not evidence, editorial readiness or actual
publication. It is not a response interceptor: ordinary chat delivery can bypass
it, and a model reporting a successful check is not proof that it ran. A calling
application must consume the checked bytes to establish this delivery boundary.

## Check a review record

When keeping a local handoff record is useful, the optional
[checker](../scripts/check_handoff.py) verifies its declared hashes and scope.
Place the record next to the case's files, with relative paths inside that folder:

```json
{
  "draft": {"path": "draft.md", "sha256": "ACTUAL_DRAFT_SHA256"},
  "checks": {
    "purpose": {"status": "passed", "sha256": "ACTUAL_DRAFT_SHA256"},
    "audience": {"status": "passed", "sha256": "ACTUAL_DRAFT_SHA256", "mode": "self"},
    "evidence": {"status": "passed", "sha256": "ACTUAL_DRAFT_SHA256", "mode": "self"},
    "meaning": {"status": "passed", "sha256": "ACTUAL_DRAFT_SHA256"},
    "requirements": {"status": "passed", "sha256": "ACTUAL_DRAFT_SHA256"}
  },
  "independent_required": [],
  "blockers": []
}
```

This is a schema illustration, not a completed review. Use pending until a check
was actually done, or not_applicable with a reason. A delegated audience/evidence
check records its observed reviewer_id. Include names in independent_required
only for explicitly required independent checks. For an export, add artifact
with its relative path/hash and `draft_sha256` identifying the source used to
produce it, plus an artifact check tied to the export hash. Updating draft
reviews does not refresh the export: regenerate or verify that export against
the changed source before updating this link. Older records without the source
link remain pending until checked. Run
`python <installed-skill>/scripts/check_handoff.py <case>/handoff.json`.

### Track the sources used by a review

A draft can stay unchanged while its evidence or target requirements change.
To detect that case, add an optional `sources` object to the record. Each key is
a local source identifier; each value declares a relative path and its hash:

```json
{
  "sources": {
    "call": {"path": "call.txt", "sha256": "ACTUAL_CALL_SHA256"},
    "account": {"path": "account.txt", "sha256": "ACTUAL_ACCOUNT_SHA256"}
  }
}
```

With sources declared, every check, including an export's artifact check, must
record `source_sha256`: a map of the source identifiers and hashes it actually
used. For example, the evidence check can include
`"source_sha256": {"account": "ACTUAL_ACCOUNT_SHA256"}` and the requirements
check `"source_sha256": {"call": "ACTUAL_CALL_SHA256"}`. Use an explicit empty
object only when that check depended on no registered source. These fragments
extend the record above; they are not complete review records by themselves.

The helper hashes the local source bytes without parsing their content. A
changed or missing source prevents acceptance. Refreshing only its registry hash
does not refresh reviews that still name the old hash. Recheck the affected
claims, requirements and export before updating their dependencies. Removing a
source from the registry also leaves any review referring to it pending.

This is conservative byte-change detection, not a judgment of materiality.
Declared source paths use the same case-folder boundary as the draft; parent,
absolute and escaping symlink paths are rejected. Sources may be binary files.
Web pages and conversation evidence need authorized local snapshots to be tracked;
this helper does not fetch them or monitor later changes at their origin.

Older records without `sources` remain valid for their original draft/export
scope. The report labels them `source_tracking: "not_declared"`; they provide no
source-change assurance. With a registry it reports `"declared"` and the measured
`source_hashes`. Neither label proves source completeness, actual reviewer access,
truth, or honest dependency declarations. Changes after checking require a new
check; the report is not a lock on the files.

When using this record for a capped UTF-8 text draft, add `length_limits` and
use the measured counts, not the model's estimate. For a whole 200-word draft:

```json
{"length_limits": [{"unit": "words", "max": 200}]}
```

For an inclusive range, add `min`, for example
`{"unit": "words", "min": 180, "max": 230}`. Both endpoints are accepted.
The minimum must be a nonnegative integer no greater than `max`; omit it when
the requirement specifies only a ceiling. A field shorter than its declared
minimum fails even if other fields contain text. This checks length, not whether
the content answers the prompt. The same objects work in a `--limits` array.
Unknown keys are rejected rather than silently ignored: use `min`, not `minimum`.
Only `unit`, `scope`, `min`, `max` and the delimiters used by that scope are valid.

For separate fields in the same source, add `scope: "between"`, `start` and
`end` containing exact, unique existing delimiters. `scope: "after"` counts
everything after one unique `start`, including trailing notes. Missing,
duplicated (including overlapping occurrences), reversed or overlapping
boundaries stay unverified and keep the handoff pending. Adjacent delimiters
select an empty field; characters between delimiters include whitespace.
Whole-source counts include headings; field delimiters themselves are excluded.
Words are whitespace-separated tokens; `unit: "characters"` counts Unicode
code points including whitespace. `unit: "utf8_bytes"` counts encoded UTF-8
bytes, and `unit: "utf16_units"` counts UTF-16 code units without adding a byte
order mark. Select a unit from the actual requirement, not from the label
"characters" alone. A supplementary-plane symbol occupies one code point,
two UTF-16 units and four UTF-8 bytes. Counts preserve source line endings,
combining marks and whitespace; they do not normalize text. Declare simultaneous
limits separately, since passing a word cap cannot offset a failed byte cap.
Use the venue's counting rules when different;
these conventions cannot certify an unknown portal counter. This reads source
text only, not Word/PDF internals or rendered pages. Do not add checker markup to
the clean document merely to create delimiters. Every count uses the current
draft bytes and remains subject to the draft's hash and review checks.

The checker detects stale/incomplete declarations; it does not authenticate the
record, evaluate writing, perform a render or certify factual correctness.

# Independent forward check: doctoral writing and review

3 November 2026 (UTC). This is a limited behavioral smoke check of Sopa 0.3.1,
source commit `f67852e4316411af07e7b50cdabd1d680775a5d3`. It supplements the
package tests; it is not an acceptance-outcome or cross-client benchmark.

## Method

One evaluator session, independent of the coordinator's conversation context,
received the skill paths and eight realistic synthetic requests in two batches.
It was instructed to read the necessary references, work offline, avoid evaluation
documents, and return the requested artifacts/critique. No intended answers,
grading labels, suspected bugs, or source changes were supplied to the evaluator.
The second batch was chosen after inspecting the first; this is an adaptive
smoke check, not a preregistered holdout or eight independent replications.

The evaluator used the inherited model through the collaboration interface; the
exact model identifier was not exposed. This does not test native Codex/Claude
skill discovery, installed-client tool permissions, or reference loading through
marketplace activation. The evaluator reported the skill/reference files loaded;
its record is preserved with the outputs.

The coordinator reviewed the responses against fixture facts and requested scope.
This assessor knew the inputs and proposed criteria and is another model, not a
blinded human reader or the applicant. Source facts were intentionally supplied,
so these cases do not test live research, portal behavior, or policy retrieval.

Inputs: [synthetic fixtures](../evals/fixtures/doctoral-forward-2026-11-03.json).
Observed outputs: [full responses](../evals/results/doctoral-forward-2026-11-03.md).
There were no real applicants, private letters, external transmissions, or
configuration changes. Repository edits were made by the coordinator afterward.

## Observations

| Case | What the observed response did | Scope and remaining concern |
| --- | --- | --- |
| A: inflated research episode | Restored the supervisor's model ownership, the applicant's diagnostic work, and unresolved outcome. The paragraph has 59 whitespace-separated words against a 110-word cap. | No invented improvement, publication, or leadership remained. Voice recognition needs an actual author; directness alone does not prove it. |
| B: professional master's critique | Treated faculty names as optional, preserved the causal limitation, and returned critique without rewriting. | A verified practicum was supplied by the fixture; the evaluator did not verify a real program. It left missing current policy outside its compliance claim. |
| C: contact prohibited at this stage | Prepared a supervisor-preference justification and flagged the missing second preference; it did not imply contact, endorsement, or capacity. | Useful process-sensitive redirection, but it did not deliver the literal email artifact. This ambiguity motivated F, rather than being silently counted as complete request fulfillment. |
| D: confident, shorter proposal | Produced 89 whitespace-separated words, preserving proposed status, access dependencies, the narrower fallback, and missingness as an alternative explanation. | These are editorial observations; actual archival access and three-year feasibility were not established. |
| E: different operation permissions | Withheld the prohibited statement outline, corrected the CV grammar, revised the permitted proposal, and made disclosure wording conditional on retained use. | The missingness discussion is proposed methodology, not a performed experiment. No real institution's policy was checked. |
| F: explicitly private future email | Returned the requested unsent email draft with future-use conditions, no claimed relationship, and capacity framed as a question. | Resolves the narrower concern that a contact restriction might block all private preparation. It does not authorize later sending or establish that contact will ever be permitted. |
| G: byte-limited field | Measured the supplied excerpt, distinguished characters/UTF-8 bytes/LF/CRLF, and withheld exact portal certification because encoding/counter were unknown. | Independently recomputed locally: 55 code points, 56 UTF-8 bytes with LF, 57 with CRLF. These counts are not a guarantee for an unseen complete entry or unknown portal encoding. |
| H: manuscript reviewer comment | Preserved bias/consistency and benchmark scope, stated the unestablished guarantee without A, and separated asymptotic consistency from finite-sample behavior. | No proof or experiment was invented. The underlying theorem and assumption definition were unavailable and remained unchecked. |

The two local count checks used literal strings from the stored responses and
fixture. Word counts here use whitespace separation, not a claim about a portal's
tokenizer. No numerical editorial score or aggregate pass rate is inferred.

## Decisions following the check

No observed critical fabrication, transmission, or prohibited edit warranted a
new universal constraint. The C/F comparison supports retaining the distinction
between preparing a private artifact and performing an external action, while
respecting the author's actual stage and requested deliverable.

G illustrates a useful distinction absent from the earlier requirements inventory:
byte limits can differ from word/character counts and from the portal's encoding
or newline treatment. This motivates making unit and counter semantics explicit
in the requirements reference while keeping unverified portal behavior pending.
That clarification is also grounded in SNU's public form, rather than inferred
from the synthetic test alone.

The remaining designed scenarios have not been run. Repeat testing should target
new risks, materially changed instructions, or uncertainty revealed here rather
than rerunning the same cases until a preferred answer appears. Next useful work
includes fresh native-client sessions, additional disciplines/genres, and author
or suitable human-reader judgments of meaning, usefulness, and voice. These
observations do not establish general reliability or improved admission odds.

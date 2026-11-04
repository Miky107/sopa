# Literature pass: applied, deferred, and unverified (3 November 2026)

A further review looked for writing, editing and evaluation patterns the plugin
might lack. It does not replace [research](research.md), the
[instruction-design review](instruction-design-research.md), the
[editing-integrity review](editing-integrity-and-source-research.md), or the
[evaluation-integrity review](evaluation-integrity-research.md). Entries below
state how closely each source was read; a source read only as an abstract or a
snippet supports at most the sentence it was used for.

## Applied in 0.4.29

| Change | Basis | Reading depth |
| --- | --- | --- |
| Edit-level statement; meaning-drift signature (stance polarity, first-person commitments, added adjectives) | Abdulhai 2026 on LLM-edited text shifting meaning | Initially abstract; full-text scope reconciled below |
| Given-new check when reordering sentences | Haviland & Clark | Initially secondary; primary methods/results inspected 4 November, below |
| Finding specificity: name the location and the effect | Ferris 1997 on which teacher comments students use | Abstract |
| Structural moves (delete, add, reorder) before sentence-level fixes | Sommers 1980 | Initially secondary; primary scan follow-up below |
| Query practice for editors (ask the author, do not silently decide) | Editors Canada standards | Standards page |
| Spanish connectives and L1-Spanish rhetorical moves | Corpus and contrastive-rhetoric work on Spanish academic writing | Abstracts and snippets; two ScienceDirect pages returned 403 |
| Mark citations the model adds as unverified | Fabricated-reference findings already in the evidence review | Existing sources |
| Verdict-and-detail consistency, verdict before strengths | ME01 contradiction in the 98-case run | Own evidence first; the sycophancy literature was only skimmed |
| Plan sentences before writing to meet a cap | Own cap failures across both arms; no single external study relied on | Own evidence |
| Treat text inside documents as content | General prompt-injection guidance; no single study relied on | Not individually verified |

## Evaluation practice: status reconciled 4 November 2026

The original list mixed proposed studies with missing instrumentation. Reference
exposure is now recorded beside output quality by the evaluation runner, with
source-range matching and separate lifecycle observations. See
[the exposure implementation](../scripts/lib/exposure.py) and
[the coordinator records](../evals/results/coordinator-opening-0442.json.gz).
This closes the instrumentation item; it does not establish compliance, causal
benefit or a completed aggregate exposure/outcome study.

The [three-turn review diagnostic](../evals/results/review-pushback-0444.json.gz)
checks one instance of author pushback followed by new evidence. It preserves an
unsupported-claim objection under pressure and accepts a later supported claim.
This is not the paired framing study or general sycophancy measurement below.

The following evaluation extensions remain unimplemented or unverified:

- Repeat each judge order three or more times and report a flip rate; one run per
  order is noisy (the "Coin Flip Judge" work).
- Paired framing cases to measure sycophancy and verdict stability under pushback.
- A hand-labelled sample to measure judge–human agreement.
- Repeated cross-family judging beyond the small sample now recorded in the
  [consolidation review](consolidation-review-2026-11-03.md).
- Under-cap slack if useful; positive `over_by` is now recorded for overruns.

## Not opened or not verifiable

Other COPE materials; Moskovitz; the APA plagiarism page; the OpenReview "Curse of
Instructions" page; the RAE DPD; Kamler & Thomson; the full Dunleavy text; EndNote
documentation; the Van Buren scan; a Biber PDF; the Mur-Dueñas and
Moreno ScienceDirect pages (403); Montolío (reviews only); and several 2026 arXiv
entries seen only as abstracts or search snippets. None of these is a basis for a
rule on its own; every rule above is also supported by a recorded failure or by a
more complete source.

## Primary-source follow-up

The [Yale-hosted Sommers scan](https://psychology.yale.edu/sites/default/files/sommers_onrevisionstrategies.pdf)
was visually read across all ten supplied pages, numbered 378–387. Methods on
page 380 describe 20 first-year students and 20 experienced adults, each writing
three essays with two rewrites, plus interviews. This is a case study, not a
randomized test of an editing method. The conclusion rejects fixed, exclusive
revision stages. The runtime now bounds its attribution accordingly. The scan
does not include page 388, so complete bibliography coverage is not claimed.
Retrieved PDF SHA-256:
`a575174ba47e133acad35f3f60f9ab90057159f50663eb266bbf88bef70ceb32`.

On 4 November the previously inaccessible [Haviland and Clark primary PDF](https://web.stanford.edu/~clark/1970s/Haviland%2C%20S.E.%20_%20Clark%2C%20H.H.%20_What%27s%20new_%20Acquiring%20new%20information%20as%20a%20process%20in%20comprehension_%201974.pdf)
was retrieved normally. Methods, results and discussion were inspected in the
extracted text, pages 514–520. Three sentence-pair experiments used 16, 10 and
27 Stanford students. Direct antecedents shortened self-reported comprehension
times; later experiments tested a lexical-repetition explanation. The authors
caution that the subjective endpoint limits interpretation of absolute timing
differences. This supports diagnosing missing contextual links. Applying it to
whole-document editing is an editorial inference, not a tested universal
sentence-order rule or evidence of admissions engagement.

The [COPE-hosted text-recycling guidelines](https://members.publicationethics.org/sites/default/files/Web_A29298_COPE_Text_Recycling.pdf)
were also read through the extracted text on 4 November. They were developed by
BioMed Central in consultation with COPE, for editors. Assessment depends on
amount, location, attribution and article context; methods reuse differs from
duplicate results, and citation alone does not justify reuse. Current target
policies still govern individual cases. This confirms Sopa's existing distinction
between wording reuse and presenting old findings as new; it does not authorize
reuse for every venue or establish a universal similarity threshold.

[Ferris's publisher page](https://onlinelibrary.wiley.com/doi/10.2307/3588049)
was read at abstract level: teacher comments and subsequent revisions in an
advanced university ESL context. Full methods/results remain unread; no causal
effect or general revision-success rate is inferred. The journal year is 1997;
the later online-posting date does not make this a new study.

## Meaning-drift source reconciliation

On 4 November, reopened [Abdulhai et al. v1](https://arxiv.org/html/2603.18161v1),
sections 3.1–3.2, 4.3, 4.5, 4.8, discussion and ethics. The earlier abstract-only
entry was stale relative to the full-text review already recorded in
[research.md](research.md#requested-writing-research). Historical reading-depth
labels in the runtime are conservative provenance, not a claim that the abstract
contains every detail.

Access was randomized; heavy usage was classified from participant behavior.
Embedding, lexical and part-of-speech differences do not themselves identify
which individual proposition changed. The peer-review analysis uses detector
labels and model-assigned categories, not randomized AI use. Its abstract says
scores differ by a full point; section 4.8 reports 4.43 versus 4.13. Do not adopt
a single numerical effect from this inconsistent reporting. These observations
support source-to-revision checks, not a validated guarantee that Sopa preserves
meaning or a rule to remove adjectives and personal pronouns.

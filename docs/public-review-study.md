# Public text–feedback–revision study

The later [abstract-experiment case](spin-review-case.md) adds a public review
history, three submitted versions, and a checked final passage. It distinguishes
changed wording from unresolved design/reporting issues and sits outside the
original ARIES sample.

Focused review dated 2 November 2026. The purpose is to identify reviewer concerns
and observable repairs, not to infer a formula for admission or paper acceptance.
All case-specific material below comes from public sources. No private applicant
material is included.

## Evidence and selection

The strongest unit is a linked original passage, reviewer concern, and author edit.
An author saying a change was made is weaker than observing the changed version.
An annotated successful document is useful for rhetorical analysis but is not a
historical review exchange. Self-reported success without the actual document is
context only. These evidence types are kept separate.

The later [ANU annotation inspection](academic-writing-practices-research.md)
adds a separate undergraduate teaching example. It is outside the ARIES sample
and does not change the counts or supply a historical revision chain below.

We screened metadata and comment excerpts for 196 records across 42 documents in the expert-annotated
ARIES test split and purposively inspected 11 comment-to-edit relationships across
nine papers for different failure/repair mechanisms. This was a qualitative
selection, not random sampling or a frequency study. No category counts or
acceptance effects were estimated. Multiple comments/edits from the same paper
are not independent evidence of prevalence.

The [ARIES paper](https://aclanthology.org/2024.acl-long.377/) describes a corpus
of review-informed changes. Its [official repository](https://github.com/allenai/aries)
provides alignment labels, comments, version IDs, and parsed papers. We used
`edit_labels_test.jsonl`, `review_comments.jsonl`, `paper_edits.jsonl`, and the
S2ORC archive. Paragraph indexing combines body text and back matter, matching
the official loader. Manual labels link comments to edits; they do not certify
that every edit is scientifically correct or resolves the comment completely.

The exact paper/review/version/edit IDs and access method are in
[the case index](../evals/public-review-cases.json). Source parses and raw essays
were kept outside this repository. The index contains identifiers and our short
analysis, not the downloaded corpus. ARIES identifies the dataset license as
ODC-BY 1.0; retain attribution if using its data in subsequent research.

Direct OpenReview forum/API access encountered verification or access errors.
The archival comparisons therefore rely on the public ARIES records rather than
claiming a fresh forum crawl. One original PDF was additionally accessible through
OpenReview's cached document route. Several historical version links could not be
opened directly. We did not bypass verification, perform rendered-PDF diffs, or
reproduce scientific experiments. Extraction artifacts remain possible.

## Linked scientific revision cases

Each row paraphrases the inspected passages and feedback. R IDs resolve to exact
review/comment/version/edit identifiers in the case index. 'Observed change'
means a change in the archived parsed versions, not independent validation of
the underlying scientific claim or proof.

| Case | Original text / reviewer concern | Observed change | Transferable criterion |
| --- | --- | --- | --- |
| R01, capsule graph model (`o2UwRc8fbXI`) | The background section assumed too much prior knowledge. | An introductory explanation was added and the mechanism description reworked. | Supply the prerequisites needed to understand the contribution at the point of use. |
| R02, GRAPHIX (`uB12zutkXJR`) | A broad claim of being over 10× smaller was not supported across the compared baselines. | The contribution wording was narrowed; the conclusion changed to approximately 2× against a more specific comparator class. | Match comparison scope to the actual evidence, consistently across sections. |
| R03, domain adaptation (`l-kqekaFvI9`) | The closest related method was discussed too briefly to make the distinction clear. | The revision added explicit methodological differences and their relevance. | Novelty requires a discriminating comparison, not a longer bibliography. |
| R04, same paper as R03 | Extensive experimentation was listed as a contribution. | That contribution bullet was removed. | Distinguish what is new from the validation used to establish it. |
| R05, Meta Continual Learning via Dynamic Programming (`QJc4HWzF7FW`) | The transition between the cumulative objective and its optimization formulation was not explained. | Added a connection through the optimality principle, formulation changes, and assumptions. | Repair a missing inferential step rather than adding a vague transition phrase. |
| R06, Fine-grained Differentiable Physics (`KPEFXR1HdIo`) | A criticism attributed implausible parameter learning to prior papers without adequate accuracy. | Removed the accusation against specific earlier work and explained the general issue with a concrete example. | Represent prior work fairly; motivation cannot rest on an unsupported weakness claim. |
| R07, graph-kernel model (`5fbUEUTZEn7`) | An efficiency discussion needed comparisons of actual runtime. | Added complexity, training/inference measurements and conditions, plus a practical search-budget discussion. | Separate asymptotic complexity, wall-clock performance, and tuning cost. |
| R08, Learned Belief Search (`xP37gkVKa_0`) | The main results presentation was too busy. | A shorter main presentation points to fuller appendix results, including uncertainty. | Improve hierarchy without discarding evidence needed to interpret the result. |
| R09, Hidden-Parameter Block MDPs (`fmOOI2a3tQP`) | The reason for a central assumption and the effect of relaxing it were hard to locate. | Added consequences of relaxation and clarified the scope of the robustness comparison. | State what an assumption enables and where the claim ceases to apply. |
| R10, On Layer Normalization in the Transformer Architecture (`B1x8anVFPr`) | The hypothesis needed comparison with a simpler competing intervention. | Added experiments on small updates and gradient clipping, with a limited interpretation. | Some reviewer concerns require research work; a polished explanation alone cannot resolve them. |
| R11, same paper as R08 | Referring to inherited implementation practices did not sufficiently document the setup. | Added an appendix with resource and hyperparameter details and a main-text pointer. | Citations to code do not substitute for the conditions needed to assess a comparison. |

Publication is verified separately where a primary record was available:
[Fine-grained Differentiable Physics appears in ICLR 2022's official program](https://iclr.cc/Downloads/2022),
and [Layer Normalization appears in ICML 2020 proceedings](https://proceedings.mlr.press/v119/xiong20b.html).
The latter is a different venue from its archived ICLR review episode. Neither
publication establishes that a particular edit caused acceptance. Same-episode
editorial decisions were not independently verified across this sample; no
accepted-versus-rejected rate is reported. Other paper outcomes are left unknown.

An aligned addition need not have been absent from every other location in the
original paper. A label with no positive edit is not evidence that the author
ignored the reviewer: they may have replied without editing, changed another
version, or fallen outside the captured alignment.

## Institutionally published successful applications

An additional [public readability review](reading-ease-evidence.md) records a
separate journal case with a decision letter, response, and visible final wording.
It is outside the ARIES sample and does not change the counts above.

[MIT CEE's resource page](https://mitcommlab.mit.edu/cee/commkit/statement-of-purpose/)
identifies both examples below as statements associated with admission to its
PhD program. The annotations are instructional explanations of rhetorical
functions, not the admissions committee's confidential deliberations, a pre/post
revision sequence, or proof that individual phrases were decisive.

| Case | Visible text and annotations | What can be learned | What cannot be inferred |
| --- | --- | --- | --- |
| A01, [CEE annotated example 1](https://mitcommlab.mit.edu/cee/wp-content/uploads/sites/9/2020/06/Annotated-Example-1.pdf) | A field-level problem leads to research experience, then explicit links between experimental skills and named research activities. The ending returns to the opening concern. | Experience, target resources, and future direction can form one argument rather than separate inventories. | Its broad opening or praise is mandatory or optimal; the annotations caused the admission. |
| A02, [CEE annotated example 2](https://mitcommlab.mit.edu/cee/wp-content/uploads/sites/9/2020/06/Annotated-Example-2.pdf) | A personal exploration opening connects to concrete engineering preparation, work performed, research interests, and prospective faculty. | A personal opening and course experience can function when they support the actual trajectory and audience. | A childhood opening is universally strong, or all coursework should be included. |

Both documents retain expressions that could trigger a simplistic style blacklist.
One uses negative parallelism; the other starts with childhood. They are
counterexamples to categorical phrase-based rejection, not endorsements of every
sentence. Contextual critique and preserving the useful parts remain necessary.
The examples are historical: do not copy their program details, factual claims,
prompts, or formatting into a current application without rechecking requirements.

We also located [MIT BE's additional annotated applications](https://mitcommlab.mit.edu/be/commkit/graduate-school-personal-statement/)
and [Iowa State's cross-discipline annotated collection](https://iastate.pressbooks.pub/statementofpurpose/chapter/section-6-annotated-sop-examples/).
The first includes examples described as successful; the second pairs statements
with prompts and pedagogical categories. The subsequent
[genre evidence follow-up](genre-evidence-followup.md) records three close readings
of visible Iowa State collection passages, without retrieved annotations or draft
pairs. They do not change the scientific comment-to-edit counts above.
A BE file with unavailable
text/oversized image access was not treated as an inspected before/after pair.

## Reddit: useful context, weaker outcome evidence

[How do you review SOPs?](https://www.reddit.com/r/StatementOfPurpose/comments/1qqg1yz/how_do_you_guys_review_your_sops/)
contains a report that a model harshly criticized supposedly successful SOPs,
and a suggestion to compare what each paragraph accomplishes rather than copy
its wording. No actual paired draft or verified admissions outcome was supplied
for that report. Use it as a calibration concern, not evidence that a particular
review system fails at a measured rate.

[Discussion of outside editing and admission](https://www.reddit.com/r/gradadmissions/comments/1ozyt1y/for_those_who_got_into_top_schools_ivies_did_you/)
includes accounts of help with emphasis and paragraph logic, and an account of
admission without outside editing. These are self-reports without inspected
draft pairs. They motivate testing whether feedback is actionable and whether
authorship is preserved; they establish neither that editing caused success nor
that paid editing is necessary.

Excluded as primary comparative evidence: requests to exchange essays privately,
promotional success claims without inspectable texts, and demonstrations that
embed model-generated reviews inside a paper. A review-looking paragraph is not
necessarily an actual review of that paper.

## Synthesis: priorities supported by these cases

This is a practical risk ordering, not a measured frequency or causal ranking:

1. Support and scope: can the reader verify the central claim at its stated strength?
2. Relevance and contribution: what is new, important, or a good fit, and relative to what?
3. Reasoning and mechanism: what connection is the writer asking the reader to infer?
4. Evaluation and conditions: are comparisons fair, informative, and sufficiently documented?
5. Structure and reader effort: can the relevant evidence be found without losing necessary detail?
6. Voice and expression: does the wording serve the author's intent without generic inflation?

For applications, the comparable chain is personal contribution → evidence →
relevance to the target → credible next step. For papers, it is research claim →
method/argument → evidence → scoped conclusion. Their common element is an
inspectable warrant, not an identical opening or prose template.

The cases justify asking what information a reader needs and whether a revision
actually supplies it. They do not justify a universal winning pattern, a complete
inventory of reviewer concerns, or prediction from a selected set of successful
examples. Publication/admission is a whole-work/whole-application decision with
unobserved causes and substantial selection bias.

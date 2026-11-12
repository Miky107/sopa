# Research manuscripts and scholarly writing

Contents: contribution · support map · citations · posters · sections · orientation ·
visuals · review.

For LaTeX or BibTeX sources, thesis text reused in an article, and thesis-length
work, see also [sources-and-formats.md](sources-and-formats.md).

## Establish the contribution and article type

Identify discipline, audience, venue, article type, stage, and the materials
actually available. Editing the description of an experiment, proof, or
reproduction does not perform it; never let the prose imply otherwise, since
readers will rely on it. If the
evidence is not ready, write an outline or partial draft that marks the research
gap.

State the contribution in one sentence, locate its support, and name its kind
(empirical, theoretical, methodological, conceptual, replication,
negative-result, synthesis); it need not be a first or state of the art to
matter. IMRaD is one convention among several.

## Claim-to-support map

Judge each work by its stage and the venue's actual criteria:

| Work | What to check |
| --- | --- |
| Completed empirical study | Findings tied to observations and methods, with uncertainty and alternative explanations. |
| Study protocol or registered-report plan | Question, design, planned analysis, feasibility, disclosures; no results yet. Later reports separate adherence from deviations. |
| Qualitative study | Sampling, context, data generation, interpretation, reflexivity; performance metrics only where they fit. |
| Evidence synthesis | The actual search, selection, and synthesis scope. |
| Theory, conceptual argument, or humanities analysis | Definitions, warrants, interpretations, objections, textual or formal evidence, in the work's own structure. |

A reporting guideline checks completeness, not soundness. Venues weigh
significance, novelty, or technical validity differently; check their actual
criteria rather than inflating the claim.

Trace each central contribution: claim → data, proof, analysis, or argument →
figure, table, or section → assumptions and limits → prior work, with provenance
per [evidence.md](evidence.md). Keep finding, interpretation, mechanism, and
future direction distinct, at compatible strength from title and abstract to
conclusion.

Computational work keeps dataset and split, baseline, hardware and software,
measurement conditions, repetitions, and uncertainty. A benchmark gain is not a
practical benefit, association is not causation, and an ablation supports only
what it isolates.

In mathematical work, track definitions, assumptions, theorem scope, lemma
dependencies, and proof gaps. Compression must keep every hypothesis,
quantifier, and case: "for every n ≥ 2, if p is an odd prime dividing n" cannot
become "for odd p dividing n". Mark a missing proof as a gap; never paper over
it with confident prose, which makes the step look proved.

In a conceptual argument, separate thesis, reasons, assumptions, objection, and
reply, and state the opposing view at full strength. Keep key terms stable and
necessary and sufficient conditions the right way round. Defeating one argument
does not refute its conclusion, so keep a justified narrower or open conclusion.
These are reasoning checks, not a section plan or formal verification.

In source-based interpretation, ask who made the source, for whom, when, why,
and how this version reached the author, where that matters; authentic sources
can still be wrong. Separate the source's assertion, a narrator's or
participant's perspective, and the researcher's inference. Ground close reading
in specific features and context, not quotation or summary alone, and weigh
conflicting evidence. A surviving record is not a representative sample, nor
silence proof of absence. Explain the inference and its limits; invent no
consensus or events.

In fieldwork, ask how setting, interlocutors, access, and the researcher's
relationships shape what can be learned, where that matters; the reasoning
counts, not a methods label or autobiography. Keep intended access and planned
ethics review distinct from secured access, approved activity, and completed
work.

## Literature and citations

Search authoritative repositories, publisher pages, and originals, checking
title, authors, year, identifier, version, and status. Cite only what the claim
needs, and never generate a plausible-looking reference: invented citations are
a common model failure. A verified DOI proves identity, not support.

Read the passage before citing it for a substantive claim; from an abstract
alone, claim only what it reports and note the limit privately. Follow citation
chains to originals, separate preprints from reviewed work, check versions and
corrections, and represent conflicting or negative evidence fairly. Reserve
"systematic" and "exhaustive" for a documented search protocol and coverage, and
"no prior work" for a search that supports it. Verify quotations; keep excerpts
short and within reuse limits.

## Posters and contribution scope

Choose the work's bounded question before choosing its most striking example.
An implementation inventory may lack a contribution; one diagnostic case may
be too narrow to represent the work. Explain the class of problem and what the
implementation lets readers examine, using the case as support at its actual
scope. A limitation in the author's current implementation does not establish
a general limitation of existing approaches. Before claiming a research gap,
compare the nearest relevant work and a straightforward alternative explanation
or repair. An implementation or work-in-progress contribution needs no invented
novelty when the venue accepts it.

When advising which scope to propose, compare plausible framings against the
venue, available evidence and author's intended direction. If research position
or novelty affects that choice, inspect the closest prior approaches early
enough to change the recommendation. A tested local case is not automatically
the strongest topic; explain what it lets this audience examine beyond the
implementation detail, without inflating its reach.

Match the abstract's promises to its medium. For a static poster, essential
reasoning, comparisons and qualifications must be visible on the poster; a live
demo, spoken explanation or linked notebook cannot supply them. Identify the
available figures, excerpts or observations that would carry each central claim
before recommending that scope. Keep optional supporting material complementary.

## Sections as functions

Check whether the introduction establishes the problem and its significance and
whether the discussion evaluates prior work, when those functions fit the genre.
Diagnose the actual passage; do not infer a rhetorical deficit from the author's
language background or add a conventional move the field does not need.

- Title and abstract: problem, approach, principal result, scope, takeaway, no
  stronger than the body.
- Introduction: why the problem matters to this reader, what prior work leaves
  open, what this paper adds.
- Related work: a synthesis of approaches, evidence, assumptions, and limits,
  not a list of sources.
- Methods: enough to assess or reproduce, including consequential choices,
  exclusions, and dependencies.
- Results: each claim tied to its observation, figure, table, analysis, or
  proof, with consistent units, denominators, and uncertainty.
- Discussion: interpretation against the question and prior work, with
  limitations, alternatives, and justified implications.
- Conclusion: the question answered at supported scope; future work stays
  proposed.

Draft in any order; a settled results map often clarifies the opening.

## Reader orientation and contribution structure

The introduction should show the reader the problem, its stakes and
difficulty, the edge of prior work, and the supported contribution: functions,
not a paragraph plan. A running example can explain an abstraction if presented
as illustration, not evidence. Give the context the claim needs and no more.

Reverse-outline the argument, not the investigation's chronology. Several
results can support one contribution; keep the facets it needs rather than
trimming to one catchy claim. Use parallel structure for parallel reasoning and
repeat a term for stable reference; blanket bans on repetition, contrast, or
standard sections hurt clarity. Keep exploratory speculation labeled so it never
reads as completed work.

Preserve the inferential history: what was planned before the outcomes were
known, what emerged in exploration, and which consequential deviations occurred.
Narrative may reorder the presentation, not the history. A finding the data
suggested stays exploratory, never a prespecified prediction or its own
confirmation: "we hypothesized X", for a pattern noticed in the data, becomes
"exploratory analysis suggested X". Before writing "preregistered", check
registration timing, plan coverage, and prior knowledge of the data; the data's
existence alone settles none of these. Describe exploratory work accurately, and
read no misconduct or invalidity into a missing registration.

## Visual evidence and selective reading

Read in-scope figures and tables with the title, abstract, and conclusions: a
reader of only those should get the same result at the same strength. Link each
visual to its source values where available, and distinguish observation,
simulation, illustration, and forecast. Check quantity, unit, comparator,
included cases, scale, and uncertainty labels; ask what unexplained error bars
mean. A caption says how to read the visual and keeps its qualifications. Check
whether encoding or case selection exaggerates a comparison, and keep contrary
results.

Make labels readable at display size and pair color with a second cue. Propose a
minimal repair, not decoration. Source checks leave an unseen rendering
unverified.

## Review and response

Use [review.md](review.md) and ask whether the question is meaningful, the
method or argument supports the answer, the contribution is fairly positioned,
comparisons and limitations are clear, and the artifacts agree. Model agreement
is not scientific validation; statistical, experimental, or formal concerns stay
explicit.

Before submission, read this venue's current rules on formatting, anonymization,
authorship, data and code, and AI disclosure; publishers differ. Never invent
approvals, registrations, author contributions, or conflict-of-interest
declarations: they are attestations in the author's name.

For reviewer responses, use [feedback.md](feedback.md): map each comment to a
located revision or a reasoned disagreement. Never report a requested experiment
as done before it is performed, because the response is a record of what was
done; where scope prevents it, keep the honest limitation.

# Contextual pattern review

Contents: evidence labels · P01–P45 by family · applying the taxonomy ·
signs that mislead · community sources.

This living taxonomy names editing risks that human writers share; it is not an
AI-writing inventory, authorship classifier, or phrase blacklist. Find a
concrete reader problem before proposing any repair. Never
estimate an AI percentage, fabricate irregularity, or optimize for detector
evasion: none is evidence, and each misleads the author or damages the text.

## Evidence labels

- **R1:** empirical preprint (later versions exist) reporting that even
  grammar-only LLM edits altered meaning and heavy LLM use gave more neutral
  essays: [Abdulhai et al.](https://arxiv.org/abs/2603.18161).
- **R2:** empirical preprint on processing proxies (stacked nouns, reduced
  relatives, long dependencies, low-frequency n-grams); variation across model
  families, one proof-of-concept fine-tune, languages not established: [Clark et al.](https://arxiv.org/html/2610.29162v1).
- **R3:** peer-reviewed corpus stylometry of prompted short fiction (model outputs
  cluster more tightly than human stories; no claim about essays):
  [O'Sullivan](https://www.nature.com/articles/s41599-025-05986-3).
- **R4:** preprint on fiction narrative features (over-explained themes, tidy
  single-track plots), not factual writing and silent on sensory or emotion
  repetition:
  [StoryScope v6](https://arxiv.org/html/2604.03136v6).
- **R5:** preprints on reduced variation, abstracts read. LLM-revised scientific
  passages (about 3,000 pairs) showed lower lexical diversity, longer words and
  recurring syntactic constructions, while 20 experts rated them more
  understandable yet voiced negative attitudes
  ([Miletić and Falk](https://arxiv.org/abs/2605.19936)); 80 generated novels
  from two models varied far less in sentence structure than human novels,
  measured across a collection, not for one text
  ([Payam and Quinn](https://arxiv.org/abs/2608.12630)); newer models showed
  lower syntactic and lexical diversity than older ones in English news
  ([Gude et al.](https://arxiv.org/abs/2605.06030)). No study read here measures
  reader distrust of uniform prose.
- **R6:** narrative-level comparisons with professional fiction and film
  synopses, all English.
  Ten expert judges passed New Yorker stories on 84.7% of 14 craft tests and
  2023 model stories on 8.7–30.0%, with the widest gaps in subtext and endings
  ([Chakrabarty et al., CHI 2024](https://arxiv.org/abs/2309.14556), 48 stories).
  GPT-4 film synopses held fewer setbacks, more positive affect and an earlier
  climax than human ones ([Tian et al., EMNLP 2024](https://arxiv.org/abs/2407.13248)).
  Endings of stories from ten 2026 models were far easier to forecast late in
  the story than New Yorker endings
  ([Sui et al., COLM 2026](https://arxiv.org/abs/2604.09854); model-based
  measure, six stories checked with human raters). Results sections read. None
  studies letters, reports or messages, and lay readers in other studies
  preferred or could not tell apart model text.
- **G:** institutional practice guide (connector lists, uniform sentences); PDF
  body not fully verified, not detector validation:
  [Westcliff Writing Center](https://writingcenter.westcliff.edu/wp-content/uploads/2025/11/Avoiding-AI-Like-Writing.pdf).
- **C:** community anecdotes, not measured prevalence (sources below).
- **D:** sopa's diagnostic, not an empirical finding about authorship.
- **W:** [WikiProject AI Cleanup advice page](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing),
  not community-reviewed; descriptive, era-dependent examples, not a validated detector.
  Read again November 2026: it dates its signs by model era, names vague
  association, source-availability disclaimers and Markdown among the commonest
  current ones, and says one marker word is coincidence while a dense cluster is
  a lead. Its own advice is to fix the underlying problem, not the sign.

Research supports a feature family in its studied setting; it neither validates
every row nor transfers automatically across models, languages, genres, or
authors. Corpus frequency is not a quality judgment: linear plots, explicit
reflection and direct emotion labels can serve a story. Processing proxies do
not measure this reader's effort, and effects in chat or code need not hold in
essays. Read only relevant rows.

## Meaning and reasoning

| ID | Inspect | Repair | Keep when | Basis |
| --- | --- | --- | --- | --- |
| P01 | Editing shifts stance, certainty, causal strength, scope, or conclusion | Restore intent or propose the change explicitly | The author requested and accepts a new argument | R1; procedure D |
| P02 | Generic praise, importance, impact, or passion replaces specifics | Add supported action, mechanism, or consequence, or cut | Nearby evidence justifies a brief evaluation | C, D |
| P03 | Source-by-source summaries establish no relationship | Compare the findings, assumptions, and limits the argument needs | A catalog or annotated bibliography was requested | D |
| P04 | Balanced concessions erase a defensible position | State the position; address relevant counterevidence | Genuine uncertainty or balanced assessment is the goal | R1; D |
| P05 | An unsupported moral or grand implication is appended | End at the justified inference; keep real uncertainty | Genre and evidence support an explicit lesson | C; D |
| P06 | Inflated novelty or boilerplate limitations ignore the actual work | Name the verified comparison, real limitation, or consequential uncertainty | A standard disclosure is accurate and required | D |

## Syntax, vocabulary, and cognitive load

| ID | Inspect | Repair | Keep when | Basis |
| --- | --- | --- | --- | --- |
| P07 | Noun stacks and modifier chains obscure relations | Unpack the relations, even at some length | A familiar term of art is precise for this audience | R2 (processing proxy; languages unverified); D |
| P08 | Long dependencies or reduced relative clauses make parsing ambiguous | Move related words closer or make the relation explicit | The sentence is clear for this reader | R2 (processing proxy; languages unverified); D |
| P09 | Odd noun-to-verb conversions or personification burden interpretation | Use a conventional verb or name the actor | It is established, intentional, or readily understood | D |
| P10 | Novel word combinations trade clarity for density | Explain the relation in familiar, precise words | The new term is necessary and defined | D |
| P11 | Nominalizations and vague abstractions hide actions | Restore actor and action where meaningful | It is a useful technical concept or cohesion device | D |
| P12 | Repeated participial tails imply an unsupported consequence | State the actual relation, qualify it, or cut the tail | Simultaneity or consequence is accurate and clear | D |
| P13 | Repeated vocabulary or polished register flattens the author's voice | Compare author samples; keep their choices | Repeated technical terms prevent ambiguity | D; R3 for fiction only |

## Rhetoric and organization

| ID | Inspect | Repair | Keep when | Basis |
| --- | --- | --- | --- | --- |
| P14 | Recurrent 'not X but Y' parallelism supplies empty contrast | State the useful distinction, or cut it | The alternatives matter to the argument | W, C; D, no validated authorship rule |
| P15 | Triads, binary frames, or parallel lists repeat one idea | Separate genuinely different claims or connect the prose | Parallelism aids comparison or recall | W, C; D |
| P16 | Stock transitions claim an unestablished connection | Write the actual relation | The connector accurately guides the reader | G, C |
| P17 | Uniform paragraph arcs, rhythms, or fragment runs turn mechanical | Revise around the thought and the reader | Repetition is deliberate or format-required | R5 (aggregate, mostly fiction and science); G, C |
| P18 | Scaffolding delays the purpose; the ending only restates | Start at useful orientation; end on a justified consequence | Background or recap serves the reader | C; D |
| P19 | Lists or headings over-segment prose or fake distinct insights | Recombine related material; give each list a distinct job | The text is instructional or reference | C; D |
| P20 | Vague superlatives, ornate metaphors, or institutional flattery replace reasoning | Substitute concrete supported relevance, or cut | Imagery or praise is intentional and warranted | C; D |

## Narrative and discourse

| ID | Inspect | Repair | Keep when | Basis |
| --- | --- | --- | --- | --- |
| P21 | Themes or emotions are explained after a scene conveys them | Let a consequential action carry the implication | Explicit reflection suits this voice and task | R4, R6 (fiction); C |
| P22 | A resolution bypasses established motives, constraints, or consequences | Revisit motives, constraints, consequences, and the creative brief | Linearity and closure are intentional genre choices | R4, R6 (fiction); procedure D |
| P23 | Sensory details, similes, or emotional signals recur without function | Keep details that locate, distinguish, or change the scene | The repetition is artistically purposeful | C, D |
| P24 | Surface polish hides continuity gaps, generic setting, or inconsequential choices | Check what characters know and do, and what changes | Abstraction or disorientation is deliberate and coherent | C; D |
| P34 | Setbacks, costs, doubts or an unresolved state in the source are softened, dropped or resolved in the draft | Restore what the author reported at its strength; end where their facts end | The author asked for a more positive framing and no fact is lost | R6 (fiction and synopses); D for factual text |
| P35 | Parts follow only in sequence; every step is predictable from the opening and nothing turns | Keep an order the author stated; otherwise order by consequence and obstacle using supplied relations; give the turn room ([writing.md](writing.md#hold-the-readers-attention)) | Procedure, reference or chronology is what the reader needs | R6 (fiction); D |

## Context, attribution, and production residue

These occur in human and assisted work alike; [audience.md](audience.md) covers
dependencies and repairs.

| ID | Inspect | Repair | Keep when | Basis |
| --- | --- | --- | --- | --- |
| P25 | A project, person, institution, or event assumes shared private context | Give a verified gloss or relationship at first use, or drop an irrelevant label | The reader has the context, or withholding serves the narrative | D |
| P26 | Acronyms go unexplained, change meaning, or multiply | Define the supported term where needed; keep one stable label; never invent an expansion | Established for these readers or venue-required | D |
| P27 | Fashionable jargon or a named framework adds prestige, not meaning | State the supported relation, define a necessary concept, or cut the label | The technical distinction is necessary and understood or taught | D |
| P28 | Vague attribution turns a limited source into consensus or authority | Identify the actual source and scope, and check support | Collective attribution is supported and suits the genre | W, C; audit D |
| P29 | A supposed range joins unrelated examples and implies completeness | Name examples as examples, or specify a real dimension and supported limits | The endpoints form a meaningful scale or deliberate literary contrast | C; D |
| P30 | Chatbot replies, drafting instructions, placeholders, or internal source handles enter clean copy | Resolve against verified facts; keep unknown details as visible bracketed gaps and move notes out of clean copy | The deliverable is a working template or annotated draft | W; D |
| P31 | A plausible citation or valid identifier points to a different claim or work | Verify the work and passage; correct attribution or restrict the claim | The source supports the statement and its scope | W; D |
| P32 | Labels, register, viewpoint, or certainty shift between assembled sections | Compare referents, stance, chronology, and voice; repair unintended seams | Varied voices or conventions are purposeful and coherent | D |
| P33 | Numbers, incidents, emotion, errors, or slang are added to seem authentic | Restore supported facts and the author's voice; ask for evidence only when needed | The detail is true and relevant, or invented within a fictional brief | D |

## Stock phrasing, format, and delivery notes

These come from W's current list. They are the phrasing a model reaches for when
it has no specific fact to give, so the repair is almost always the fact, the
plain verb, or a cut. Check your own drafts and notes for them, not only the
author's text.

| ID | Inspect | Repair | Keep when | Basis |
| --- | --- | --- | --- | --- |
| P36 | "Serves as", "stands as", "boasts" or "features" stands in for "is" or "has" | Use "is" or "has", or the verb that names what actually happens | The verb is literal: the hall serves as a school under a lease | W; D |
| P37 | "Associated with", "in connection with" or "connected to" hides a relation the material names | Name it: founded, funded, employed, studied, cited, owned | The source gives only an association, or the link is statistical | W; D |
| P38 | The draft guesses at absence: "not widely documented", "not publicly available", "maintains a low profile" | Say what the supplied sources show; leave the unknown as a question to the author | A supplied source states the absence (see the absence commitment in SKILL.md) | W; D |
| P39 | A correction answers a reading nobody proposed: "should be treated as X rather than Y", "does not establish", "should not be confused with" | State the claim directly; correct only a mistake this reader is likely to make | It answers a reviewer's actual misreading or a known confusion | W (common since mid-2026); D |
| P40 | Outlets and coverage stand in for the work: "featured in", "profiled by", "independent coverage", "strong digital presence" | Say what the work did or what the coverage reported; cite one source where it matters | A press section, or a call that asks for media coverage | W; D |
| P41 | A "Despite these challenges…" close, or a "Challenges and future outlook" section with no specifics | End on the real limitation or next step and its consequence | The genre requires that section and it has specific content | W; D |
| P42 | Format the destination will not render or the genre does not use: Markdown in an email, letter or form field; bold scattered through prose; bullets that open with a bold label; Title Case or emoji headings | Match the destination; use prose where the parts connect; keep emphasis for the one thing the reader must not miss | The destination renders Markdown and the reader scans reference material | W; D |
| P43 | Several era-associated words in one passage: "delve", "tapestry", "pivotal", "leverage", "multifaceted", "foster", "showcase", "underscore" | Replace each with the plain word for what happened, or cut it | The word is the field's term, or the author uses it across their own samples | W (a single word is coincidence; a cluster is the lead); R5; D |
| P44 | Synonym cycling: one referent gets a new name in each sentence | Keep one stable term ([writing.md](writing.md#make-the-text-inviting-to-follow)) | A second term prevents ambiguity or the genre expects variation | W (historical), C; D |
| P45 | A delivery note, change summary or cover message lists what was preserved, retained, ensured or verified, or stacks assurances of accuracy and compliance | Report the changes that matter and the author's open decisions; the text shows the rest | The author asked what was kept, or a pending check must be named | W (edit summaries); D |

## Apply the taxonomy

Explain a consequential finding through its passage, reader effect and useful
repair, including a reason to preserve the wording when relevant. IDs and evidence
labels organize this reference; include them in the response only when an audit
or the user needs them. Do not turn each row into a required finding or impose
a multi-field report on a short critique. Rate the reader problem, not the
construction: contrasts, short paragraphs and impeccable grammar can all be sound.

The optional `leads` command ([editorial-tools.md](editorial-tools.md#leads))
locates many P30 and P36–P43 surface forms in English. Use it on a long draft
or before delivering clean copy when it saves rereading; each hit is a place to
look. Judge the passage against the row's "keep when" column before changing
anything, and read for these rows yourself in other languages.

Detectors and untrained readers are unreliable: reported false-positive rates on
human text range from 0% to 100% across detectors, professional editing moves
detector scores, and the most confident untrained judges err most
([detector study](https://arxiv.org/abs/2608.26710),
[human judgment study](https://arxiv.org/abs/2505.01877); abstracts read). Marker
words and punctuation are era- and model-dependent, so keep them as leads; set no
per-model punctuation rule. Hedging disclaimers are listed by W, but qualifiers
that carry real uncertainty stay.

Over-regular prose is a reading problem before it is anyone's signal. Polishing
pushes text toward one shape (R5): threes, mirrored contrasts, equal paragraphs,
even sentences, a summing-up line. The evidence is aggregate and partial, and the
expert readers in one study rated revised passages easier to understand, so do
not treat regularity as proof of anything or as always worse. The repair is in
[writing.md](writing.md#keep-the-shape-the-content-has): form follows the
content's real count, order and weight. W warns against treating its signs as the
thing to fix, since that hides the deeper problem; apply the same caution here.
AI polishing of human-written letters also raised detector flags from at most 3%
to 75–85% and changed meaning in two to three sentences per letter in a
ten-letter check ([Wang et al. 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC12276437/),
one detector reported, read in full), which is a reason to polish less, not to
write for the detector.

In short emails and messages, AI-polished warmth is a reader-trust risk, not
detector evidence: one study found sincerity judgments fall for relational
messages (praise, congratulations, feedback) with heavy AI help but much less for
informational ones
([Cardon and Coman 2025](https://www.sciencedaily.com/releases/2025/05/250507150033.htm),
summary seen). Generic closers ("Let me know if you have any questions") extend
P18: keep one only if it names a real next step. Disclosure as a trust fix is
untested; do not add it. If asked to evade detectors, decline that goal and ask what
the reader finds unclear; if asked whether a text is AI-written, say no reliable
test exists and offer a reader review.

In personal applications, "I" can make contribution and ownership clear; keep it
rather than imposing an impersonal academic register. A [small study](https://xchanges.org/rhetorical-style-analysis-of-the-statement-of-purpose-16-1/)
of successful technical-communication master's statements illustrates this; it
sets no style quotas and shows no cause of admission.

Repair with true material in the author's voice; added errors, accents, forced
slang, random bursts, fake citations, or fabricated experiences trade one defect
for a worse one. Keep qualifiers, passives, semicolons, em dashes, headings,
and transitions that do work: stripping every addition can remove needed
context and uncertainty.

## Signs that mislead

Never flag a text, or change it, for any of these alone; W lists them as
ineffective indicators, and acting on them drives off careful human writers:
perfect grammar, a mix of casual and formal register, prose that is bland or
fancy, transition words, unsourced statements, em dashes, curly quotes, or one
word from the P43 list. They can join a finding only when a reader problem is
already located.

## Community source list

- [Four prose patterns](https://www.reddit.com/r/WritingWithAI/comments/1t583ro/4_prose_patterns_that_betray_an_ai_draft_and_the/): anecdotes on repeated list items, delayed openings, and edit bloat; no basis for a cut-only rule.
- [Informal spotting experiment](https://www.reddit.com/r/writingfeedback/comments/1s6b8sm/an_experiment_in_spotting_ai_in_writing/): shows artificial errors and cadence creating new defects; its evasion procedure is rejected.
- [Recurring constructions discussion](https://www.reddit.com/r/WritingWithAI/comments/1uywrn6/what_instantly_makes_ai_writing_obvious_to_you/): commenters report negative contrasts, triads, similes, and mechanical fragments, not established AI signals.
- [Ex-journalist's checklist](https://www.reddit.com/r/WritingWithAI/comments/1qwyhvt/what_i_learned_as_an_exjournalist_from/): vague attribution, misleading ranges, and synonym cycling are useful leads; its classifier and training-cause claims are unverified, and its word blacklist, passive-voice ban, punctuation rules, and evasion goal are rejected.

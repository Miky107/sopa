# Contextual pattern review

This is a living taxonomy of editing risks, not an exhaustive inventory of AI
writing, an authorship classifier, or a list of forbidden phrases. Human writers
also use these forms. Look for a concrete reader problem before proposing an edit.
Never estimate an AI percentage, fabricate irregularity, or optimize for evasion.

## Evidence labels

- **R1:** empirical preprint on meaning changes during editing:
  [Abdulhai et al.](https://arxiv.org/html/2603.18161v1).
- **R2:** empirical preprint on linguistic processing proxies; English and
  model/domain dependent: [Clark et al.](https://arxiv.org/html/2610.29162v1).
- **R3:** published corpus stylometry of prompted short fiction:
  [O'Sullivan](https://www.nature.com/articles/s41599-025-05986-3).
- **R4:** preprint on narrative features in fiction, not general factual writing:
  [StoryScope v6](https://arxiv.org/html/2604.03136v6).
- **G:** institutional practice guide, not a detector validation:
  [Westcliff Writing Center](https://writingcenter.westcliff.edu/wp-content/uploads/2025/11/Avoiding-AI-Like-Writing.pdf).
- **C:** community anecdotes, not measured prevalence: the three Reddit threads
  in the local community source list below.
- **D:** sopa's proposed diagnostic, not an empirical finding about AI authorship.

Research support applies to a feature family in the studied setting. It does not
validate every practical diagnostic below or generalize automatically to a new
model, language, genre, or author. Read only the relevant rows.

## Meaning and reasoning

| ID | Inspect | Repair when it causes a problem | Keep when | Basis |
| --- | --- | --- | --- | --- |
| P01 | Editing changes stance, certainty, causal strength, scope, or conclusion | Compare to original intent and restore or explicitly propose the substantive change | The author requested and accepts a new argument | R1; procedure D |
| P02 | Generic praise, importance, impact, or passion replaces specific content | Add supported action, mechanism, or consequence; otherwise cut | A short evaluation is already justified by nearby evidence | G, C |
| P03 | Source-by-source summaries never establish a relationship | Compare findings, assumptions, agreements, and limits needed for the argument | A catalog or annotated bibliography was requested | G; D |
| P04 | Balanced concessions erase an author's defensible position | State the position and address relevant counterevidence | Genuine uncertainty or a balanced assessment is the goal | R1; D |
| P05 | A moral or grand implication is appended without support | End at the justified inference; retain real uncertainty | The genre and evidence support an explicit lesson | C; D |
| P06 | Inflated novelty or boilerplate limitations make no contact with the work | Name the verified comparison, actual limitation, or consequential uncertainty | A standard disclosure is accurate and required | D |

## Syntax, vocabulary, and cognitive load

| ID | Inspect | Repair when it causes a problem | Keep when | Basis |
| --- | --- | --- | --- | --- |
| P07 | Noun stacks and compressed modifier chains obscure relations | Unpack who/what relates to what, using a few extra words if needed | A familiar term of art is precise for this audience | R2 |
| P08 | Long dependencies or reduced relative clauses make parsing ambiguous | Bring related words closer or make the relation explicit | The sentence is clear and suits the reader | R2 |
| P09 | Unusual noun-to-verb conversions or personification burden interpretation | Use a conventional verb or identify the actual actor | The expression is established, intentional, or readily understood | R2 |
| P10 | Novel word combinations substitute density for clarity | Explain the relation in familiar, precise language | The new term is necessary and defined | R2; D |
| P11 | Nominalizations and vague abstractions conceal actions | Restore an actor and action where meaningful | Nominalization is a useful technical concept or cohesion device | D; related grammatical corpus research |
| P12 | Repeated participial tails imply an unsupported consequence | State the actual relation, qualify it, or remove the tail | Simultaneity or consequence is accurate and clear | D |
| P13 | Repeated vocabulary or a polished register flattens the author's voice | Compare relevant author samples and preserve their choices | Repeated technical terms prevent ambiguity | R3 motivates attention to variation; diagnostic D |

## Rhetoric and organization

| ID | Inspect | Repair when it causes a problem | Keep when | Basis |
| --- | --- | --- | --- | --- |
| P14 | Recurrent negative parallelism such as 'not X but Y' supplies empty contrast | State the useful distinction directly or remove it | The alternatives matter to the argument | C; D, no validated authorship rule |
| P15 | Triads, binary frames, or parallel lists repeat one idea | Separate genuinely different claims or use connected prose | Parallel structure improves comparison or recall | C; D |
| P16 | Stock transitions claim a connection without establishing it | Write the actual causal, contrasting, or qualifying relation | The connector accurately guides the reader | G, C |
| P17 | Uniform paragraph arcs, sentence rhythms, or fragment sequences become mechanical | Revise around the thought and reader's needs | Repetition is deliberate or required by the format | G, C |
| P18 | Introductory scaffolding delays the purpose; ending merely restates | Start at the useful orientation and conclude with a justified consequence | Background, recap, or summary serves the reader | G, C |
| P19 | Lists/headings over-segment prose or create fake distinct insights | Recombine related material; give lists distinct jobs | The document is an instructional or reference artifact | C; D |
| P20 | Vague superlatives, ornate metaphors, or institutional flattery substitute for reasoning | Replace with concrete supported relevance or remove | Imagery or praise serves an intentional, warranted purpose | C; D |

## Narrative and discourse

| ID | Inspect | Repair when it causes a problem | Keep when | Basis |
| --- | --- | --- | --- | --- |
| P21 | Themes or emotions are explained repeatedly after a scene already conveys them | Let a consequential action carry the implication | Explicit reflection belongs to this voice and task | R4, C |
| P22 | Tidily linear plotting and effortless resolution erase meaningful agency | Revisit motives, constraints, consequences, and the creative brief | Linearity and closure are intentional genre choices | R4; procedure D |
| P23 | Sensory/body descriptions, similes, or emotional signals recur without function | Keep details that locate, distinguish, or change the scene | Repetition or sensory emphasis is artistically purposeful | R4, C |
| P24 | Surface polish hides continuity gaps, generic setting, or inconsequential choices | Check what characters know/do and what changes | Abstraction or disorientation is deliberate and coherent | C; D |

## Apply the taxonomy

For a finding record ID, passage, observed pattern, concrete effect, evidence label,
confidence, minimal repair, and a reason to preserve it if appropriate. Rate the
reader problem, not the presence of a construction. A contrast can be useful;
a short paragraph can be effective; impeccable grammar is not suspicious.

In personal application writing, first-person reference can make contribution and
ownership clear. Do not remove every “I” to impose an impersonal academic register.
A [small stylistic study](https://xchanges.org/rhetorical-style-analysis-of-the-statement-of-purpose-16-1/)
of successful technical-communication master's statements illustrates this genre
difference; it does not establish ideal pronoun, contraction, or sentence-length
quotas, or explain which choices caused admission.

Do not add errors, accents, forced slang, random bursts, fake citations, or
fabricated experiences. Do not strip all qualifiers, passives, semicolons,
em dashes, headings, or transitions. Cutting every addition can remove necessary
context and uncertainty. Review meaning after every intervention.

## Community source list

- [Four prose patterns](https://www.reddit.com/r/WritingWithAI/comments/1t583ro/4_prose_patterns_that_betray_an_ai_draft_and_the/): anecdotal observations about repeated list items, delayed openings, and edit bloat; no universal rule that edits may only cut.
- [Informal spotting experiment](https://www.reddit.com/r/writingfeedback/comments/1s6b8sm/an_experiment_in_spotting_ai_in_writing/): illustrates how artificial errors and cadence can produce new defects; do not adopt its evasion procedure.
- [Community discussion of recurring constructions](https://www.reddit.com/r/WritingWithAI/comments/1uywrn6/what_instantly_makes_ai_writing_obvious_to_you/): negative contrasts, triads, similes, and mechanical fragments are reported by commenters, not established as universal AI signals.

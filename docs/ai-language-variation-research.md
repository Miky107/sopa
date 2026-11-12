# AI-associated language: population shifts, individual texts, and reader evidence

Accessed 3 November 2026 UTC. This follow-up distinguishes vocabulary trends,
disclosed writing assistance, historical detector behavior, and a creative-writing
experiment. It deepens the [research index](research.md) without adding a word
blacklist, authorship verdict, or a new quality score. No underlying analysis was
reproduced. Study affiliations are context, not evidence of present supervision
availability or universal disciplinary agreement.

## Tübingen/Northwestern: excess vocabulary is a corpus estimate

[Kobak et al., Science Advances 2025](https://doi.org/10.1126/sciadv.adt3813)
analyzed 15.1 million English biomedical abstracts from 2010–2024. Frequencies
count abstracts containing a word, not every repeated token. Its counterfactual
extrapolates earlier frequencies; content/style and part-of-speech annotations
involve author judgment. The inferred lower bound depends on attributing excess
style vocabulary to LLM influence, not directly observed usage histories.

The authors explicitly cannot identify individual assisted abstracts or separate
direct use from people adopting model-associated wording. Different editorial
filtering and publication delays may affect subgroup estimates. The deposited
published version is the source inspected here.

Main introduction, results, discussion, methods, and extracted captions were read
from the [published Europe PMC XML](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12219543/fullTextXML)
after the publisher returned 403. No figure rendering, supplement, corpus/code
audit, or causal validation was performed. Lexical change does not establish
misconduct, reader difficulty, or scientific error in a particular paper.

## Nagoya: disclosure is an observable label, with limitations

[Inooka, Yuki, and Nishiguchi, Ophthalmology Science 2026](https://doi.org/10.1016/j.xops.2026.101418)
compared discussion sections in 633 articles from one journal, 28 disclosing
writing-related AI assistance. That category includes varied text-preparation
tools; nondisclosure does not establish non-use. Disclosed articles had higher
predefined vocabulary density and greater formula-based complexity. The study
did not test human comprehension, conceptual clarity, or scientific quality.

Resampling by year and first-author affiliation context, multiplicity adjustment,
and leave-one-out checks do not supply missing pre-assistance drafts or random
assignment. Affiliation is not native language or drafting responsibility.
Topic/subspecialty was not modeled; technical syllable counting may distort
formula scores. The comparison dictionaries were not matched on baseline
frequency or grammatical composition. These are associations within a selected
journal, not an individual-text detector or proof that assistance caused difficulty.

The [PMC article](https://pmc.ncbi.nlm.nih.gov/articles/PMC13694793/) and
[published XML](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13694793/fullTextXML)
supplied the substantive methods, results, discussion, and declaration. No
rendered figures/tables, disclosure annex, raw corpus, code, or scoring
replication was audited. Publication was September 2026; the collection is November.

## Stanford: historical detector findings are not a writing prescription

[Liang et al., Patterns 2023](https://doi.org/10.1016/j.patter.2023.100779)
reported seven detectors applied to 91 TOEFL essays and 88 US school essays,
with frequent false positives in the former. These samples differ in source,
age/educational setting, and genre; they do not isolate language background by
random assignment. Wording interventions changed classifications, not verified
writing quality. The paper's subsequent scholarly examples and recommendations
do not establish every modern detector's performance or an author's proficiency.

The complete short published main text was read from
[Europe PMC XML](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10382961/fullTextXML)
after publisher access failed. The related preprint's full methods, original
essays, detector versions, and code were not audited. No detector or evasion
procedure was run for Sopa. The appropriate editorial question remains whether
wording serves this author, reader, and task; simpler vocabulary is not evidence
of artificial authorship or an instruction to add ornate language.

## UCL/Exeter: individual ratings and collective variation can differ

[Doshi and Hauser, Science Advances 2024](https://doi.org/10.1126/sciadv.adn5290)
retained 293 writers and 600 evaluators after attrition/exclusions. Randomized
access to optional GPT-4 ideas supported comparisons of eight-sentence stories;
actual idea uptake was voluntary. Some ratings improved while embedding-based
cross-story similarity increased. Similarity is not plagiarism or a measurement
of personal voice. Divergent-association scores are task proxies, not fixed
creative ability; evaluators' publishability ratings are not publisher decisions.

Main methods, results, and discussion were read from
[published XML](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11244532/fullTextXML).
Selected supplement pages 21–24 were read; pages 21 and 23 were rendered.
One high-novelty human-only example reverses who owns a dream; a low-novelty
example recounts a fishing trip. This suggests examining narrative development,
not prescribing twists: selected ratings do not isolate the cause or establish
comprehension, enjoyment, or general quality. These are rated examples, not
historical review–revision pairs.

No raw-data, complete 77-page supplement, preregistration, or statistical
replication was audited. Controlled prompts, short English fiction, nonprofessional
participants, and a historical model limit transfer to applications or papers.

## Consequences for Sopa

These are design deductions, not effects established for the plugin:

| Review situation | Decision grounded in the actual task |
| --- | --- |
| A familiar word appears on an online AI-word list | Inspect its meaning and job in the sentence; keep accurate useful wording. |
| An unfamiliar phrase sounds impressive but leaves the relation unclear | Locate the missing relation and repair it from supported information, without guessing a technical meaning. |
| Two writers use the same conventional methods phrase | Check precision and attribution where relevant; similarity alone is not an editing defect. |
| A writing sample's background is unknown | Diagnose the visible passage; do not infer language proficiency, identity, or authorship from its vocabulary. |
| A proposed revision improves a formula score | Recheck meaning, necessary terminology, and reader feedback separately. |
| A fictional scene is easy to decode but merely repeats its setup | Ask what develops for the intended reader; preserve quiet description or deliberate repetition when it serves the brief. |

Existing [pattern guidance](../skills/sopa/references/patterns.md),
[audience guidance](../skills/sopa/references/audience.md), and
[reading-evidence distinctions](reading-ease-evidence.md) already implement the
broad editorial stance. This pass changes research coverage, not runtime version
or proof of reliable model compliance. The earlier semantic-preservation and
feedback-length failures remain unresolved.

## Access, identifiers, and source provenance

The two Science publisher pages returned 403; the public Europe PMC full-text
API supplied their deposited articles. The creativity PMC browser page showed
a challenge; its supplement was obtained through the public Europe PMC
`supplementaryFiles` API, not an authenticated or challenge-bypassed session.
The Nagoya article was also readable through PMC. Sources remain outside the repo.

A detector-study discovery lead gave DOI `10.1016/j.patter.2023.100777`.
Repository metadata identified that as a different radiomics article, so it was
rejected. Title/author checks located the Patterns study at `100779`, confirmed
by its XML and the [Stanford publication record](https://scale.stanford.edu/publications/gpt-detectors-are-biased-against-non-native-english-writers).
This was a coordinator source check, not a native Sopa test or an error attributed
to the study. A resolving identifier alone is insufficient.

| Deposited source | SHA-256 |
| --- | --- |
| Vocabulary article XML | `d1c2023b468e063037dad9080b4ca49af0ca74b4dc2f5a1acff63495f6028b47` |
| Disclosed-language article XML | `e421f8100b05495eb3cb1e09c23487c7ca4d005fb445ea5ac8e946830f0ac9d5` |
| Detector article XML | `0f4d1cf28aa78a7567d73885ae17b0df07f02d8870382827ac0be0e7e8c322f3` |
| Creativity article XML | `b2c224cffef57e1e045f3112700d4899c4bd778925cfe4a31a74da46fa1a8437` |
| Creativity supplement PDF | `8470328004a9e01d6d5a8cf021765840c39d0b2e3616f776abb63420b1d8ee3d` |

## Re-audit (2026-11-12)

Citation audit and literature refresh. Findings applied to `patterns.md`:

- R1 is a preprint with later versions; R2 and R4 are preprints; R3 is peer-reviewed
  and fiction-only. R2 does not cover conversions (P09) or novel combinations (P10);
  R4 does not cover sensory or emotion repetition (P23). Those rows now cite D or C.
- Added detector and human-judgment calibration:
  [arXiv 2608.26710](https://arxiv.org/abs/2608.26710) (false positives 0–100% across
  13 detectors; editing moves scores) and
  [arXiv 2505.01877](https://arxiv.org/abs/2505.01877) (confident untrained judges err most).
- Short messages: Cardon and Coman 2025 (IJBC, read via ScienceDaily) found sincerity
  judgments depend on message type; disclosure as a fix was not tested.
- Not verified: Reddit sources, the Westcliff PDF body, publisher pages for Kobak and
  Liang (read earlier through Europe PMC), a BLUF/HBR "30% faster replies" figure,
  and blog claims of marker decay.

## Over-regular prose (2026-11-12)

Question: is there evidence that "too perfect", uniform prose is a property of
model-revised text, and that readers respond badly to it? Abstracts were read
unless stated; no analysis was reproduced.

- [Miletić and Falk, arXiv 2605.19936](https://arxiv.org/abs/2605.19936): about
  3,000 human scientific passages and LLM revisions. Revisions used certain
  syntactic constructions more often, longer and more complex words, and lower
  lexical diversity. In a pilot with 20 domain experts the revised texts were
  generally rated more understandable and exciting, while the experts expressed
  negative attitudes toward LLMs. Uniformity is therefore not shown to hurt
  comprehension.
- [Payam and Quinn, arXiv 2608.12630](https://arxiv.org/abs/2608.12630): 20 novels
  per model and style from GPT-5.5 Thinking and Qwen3-14B against 205 and 65 human
  novels. Generated novels vary far less from one another in sentence structure;
  readability, punctuation and within-novel sentence-length variability are also
  compressed. Two models, fiction, collection-level: one generated novel can
  resemble human fiction.
- [Gude et al., arXiv 2605.06030](https://arxiv.org/abs/2605.06030): newer models
  show lower syntactic and especially lexical diversity than older ones in English
  news. The abstract gives no sentence-length result.
- [Wang et al., JAAD International 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC12276437/)
  (article read): published dermatology research letters were 97–100% classified
  human by GPTZero; after ChatGPT polishing 75–85% were flagged AI-generated. In ten
  letters checked by hand, meaning changed in two to three sentences each.
  Originality.AI is reported as similar without figures. The texts were already
  professionally edited.
- [WikiProject AI Cleanup advice page](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing)
  (first 130,000 of 244,000 characters read): lists the rule of three, negative
  parallelism and rigid outline formulas, and states that the signs are
  observations, appear in human text, and should not be treated as the problems
  to fix.

Rejected or unsupported: a search summary attributed burstiness findings to
[arXiv 2608.28986](https://arxiv.org/abs/2608.28986) (Korean poetry) and
[arXiv 2511.17575](https://arxiv.org/abs/2511.17575) (random text and Zipf's
law); neither abstract mentions burstiness, so neither is cited for it. A
Psychology Today essay on polished prose cites no study. A vendor figure that 78%
of readers spot AI text in ten seconds has no source. No study read here measures
reader distrust of uniform prose, and uniform 14–22-word sentence ranges from
practitioner lists are unverified.

Applied to Sopa: `writing.md` gains a check on form the content did not require,
repaired from the content's real count, order and weight, with no manufactured
variety; `patterns.md` adds label R5 and cites the Wikipedia page for P14 and P15.
Review status is no longer attached to deliverables as a label.

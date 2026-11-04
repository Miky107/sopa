# Editing integrity, source markup, long documents, and Spanish norms

Updated 3 November 2026 UTC. This focused review covers four gaps in Sopa's
runtime guidance: reused wording, citation and document markup, long-document
consistency, and Spanish norms. It is not a systematic review. Official policy,
research findings, teaching advice, and practitioner opinion are kept apart,
and only pages actually opened are cited. The
[instruction-design record](instruction-design-research.md) is its companion.

## Text recycling, self-plagiarism, and patchwriting

### What the sources establish

The Text Recycling Research Project (TRRP)
[Best Practices for Researchers](https://textrecycling.org/resources/best-practices-for-researchers/)
(v1.1, April 2021) defines text recycling as reuse of one's own prose, visuals,
or equations, identical or substantively equivalent, not marked as a quotation,
with at least one shared author. It is neither always acceptable nor always
misconduct. Two points bear directly on editing. Changes to recycled methods
language that "do not correspond with actual changes in the new study can
confuse readers", and "authors should avoid making superficial changes in
recycled material." Where recycling is not appropriate, writers should "begin
from a blank document." Disclosure goes in the cover letter or, without a
journal policy, a note to readers; copyright and co-author agreement also apply.

The TRRP
[guide for researchers](https://textrecycling.org/files/2021/06/Understanding-Text-Recycling_A-Guide-for-Researchers-V.1.pdf)
(2021, full PDF extracted) sets out four categories:

- developmental recycling from unpublished drafts, theses, or proposals,
  "generally considered acceptable";
- generative recycling of parts of a published text in a new contribution, with
  methods and materials the most widely accepted case;
- adaptive publication for a new audience, genre, or language, acceptable only
  with transparency and publisher permission;
- duplicate publication, rarely ethical; superficial changes meant to disguise
  it are "equally unethical."

Most editors, it says, do not see recycling from a dissertation as
problematic; conference norms differ by field; grant proposals should mark
recycled material and cite its source.

The ICMJE
[overlapping-publications section](https://www.icmje.org/recommendations/browse/publishing-and-editorial-issues/overlapping-publications.html)
(no section date shown) is the official rule for journals that adopt it.
Duplicate publication overlaps substantially "without clear, visible
reference"; overlap must be disclosed at submission; a meeting abstract does
not bar a full report. It does not address theses.

An editorial by
[O'Boyle et al., Conservation Physiology 2026](https://doi.org/10.1093/conphys/coag047)
(PMC full text) summarises COPE guidance. Methods, required statements,
limited background, and thesis-derived articles are acceptable with conditions. Reused
results and conclusions are not acceptable. Its test is "whether previously
published material is presented as novel." It is one journal's reading of COPE,
not COPE's own text.

For others' words, APA's
[Avoiding Plagiarism guide](https://apastyle.apa.org/instructional-aids/avoiding-plagiarism.pdf)
(7th edition PDF) requires quotation marks for copied wording, "even your own
words from a previous paper", and advises paraphrasing from notes. Howard's
[A Plagiarism Pentimento](http://www.citationproject.net/wp-content/uploads/2018/03/Howard-Plagiarism-Pentimento.pdf)
(1992 journal issue) named patchwriting: copying, deleting words, altering
grammar, or "plugging in one-for-one synonym substitutes". She treated it as a
learning strategy rather than theft. Jamieson and Howard's
[Citation Project chapter](https://sandrajamieson.net/wp-content/uploads/2013/02/jamieson-sandra-rebecca-moore-howard-newdigitalscholar-ch5.pdf)
redefines it neutrally as "staying close to the language or syntax of the
source". The [Citation Project summary](http://www.citationproject.net/studies/writing-from-sources/)
reports patchwriting in 52% of 174 first-year papers from 16 US institutions.

### What remains advice or opinion

TRRP guidance is expert consensus, not policy. Acceptable proportions, recycled
introductions, and conference norms vary by venue. APA's quotation rule for
self-reuse is stricter than TRRP's methods advice; the venue decides. Citation
Project data describe US first-year students, not researchers. Patchwriting
describes a text, not an intent.

### Implications for Sopa

- When an author identifies reused text, ask whether its source is published.
  Keep identified methods, materials, and required statements verbatim unless
  the method changed; rewording to lower a similarity score misleads readers.
- Never offer synonym swaps or reordering to disguise reuse. When reuse is
  inappropriate, offer to draft afresh from the author's notes or outline.
- For thesis-to-article or grant reuse, name the disclosure routes (cover
  letter, note to readers, citation of the thesis) and defer to venue policy.
- When a paraphrase tracks a cited source's order and wording, mark it as close
  paraphrase and offer a quotation or a rewrite from notes, without alleging
  misconduct.

## Preserving source markup and citations

### What the sources establish

Reference fabrication is measured.
[Walters and Wilder, Scientific Reports 2023](https://doi.org/10.1038/s41598-023-41032-5)
(Europe PMC full text) checked 636 citations from ChatGPT literature reviews on
42 topics: 55% were fabricated with GPT-3.5 and 18% with GPT-4. Of the real
ones, 43% and 24% had substantive errors, often in volume, issue, pages, or
date. [Ansari 2026](https://arxiv.org/abs/2602.05930) (abstract) reports 100
fabricated citations in 53 accepted NeurIPS 2025 papers, about two-thirds total
fabrications and over a quarter real works with corrupted details. Both concern
generation from memory. No study was found that measures citation-key damage
while an LLM copyedits a supplied manuscript.

Markup damage during editing is measured only indirectly.
[TeXFix-Bench](https://arxiv.org/abs/2608.07617) (abstract) tested seven LLMs
on 10,437 LaTeX, Typst, and Markdown repairs. Compile success was 56.7–84.2%,
yet 13.6–18.5% of compiling repairs "materially alter document text"; its
annotation agreement was low (κ 0.34). [FineEdit](https://arxiv.org/abs/2502.13358)
(abstract) reports models struggle where "structural accuracy and strict
adherence to domain conventions are required." [LaTeXpOsEd](https://arxiv.org/abs/2510.03761)
(abstract) found personal data, credentials, and internal discussion in
comments and unused files of arXiv source submissions.

Tool documentation sets mechanical limits. The
[Pandoc manual](https://pandoc.org/MANUAL.html#citations) allows internal
punctuation in `[@key]` citations; a trailing period is excluded, but
`@Foo_bar--baz` parses as `Foo_bar`, so punctuation edits beside a key can
change it. [Zotero's plugin documentation](https://www.zotero.org/support/word_processor_plugin_usage)
says manual citation edits stop updates, bibliography edits "will be
overwritten the next time Zotero refreshes the document", prefix and suffix
fields are "always preferable", and unlinking is irreversible.
[latexdiff](https://ctan.org/pkg/latexdiff) (CTAN, 2026-01-02) marks up
differences between two LaTeX files.

### What remains advice or opinion

No source sets a standard for how an AI editor must treat markup; byte-level
preservation is an engineering inference. Benchmark papers were read as
abstracts only. EndNote field behaviour was not checked.

### Implications for Sopa

- Edit prose only. Keep commands, environments, `\cite`, `\ref` and `\label`
  keys, math, macros, comments, Pandoc keys, and BibTeX entries byte-identical
  unless the user asks for a markup change.
- After editing, check punctuation adjacent to citation keys.
- Never add, complete, or correct a reference from memory. Flag a suspect entry
  with the reason and ask for a DOI or the source.
- In Word with Zotero or EndNote, express citation-text changes as prefix or
  suffix edits rather than retyped field results.
- Report which markup changed, ideally none, and offer a diff; for LaTeX,
  mention latexdiff.
- If comments look sensitive and the source will be posted, say so; leave them
  in place unless asked.

## Long documents

### What the sources establish

Long-context degradation is consistently measured, but on retrieval-like
tasks. [Liu et al., Lost in the Middle](https://arxiv.org/abs/2307.03172)
(TACL) found accuracy highest when relevant information sat at the start or end
of the input. [NoLiMa](https://arxiv.org/abs/2502.05167) (ICML 2025) found 11 of
13 models fell below half their short-context score at 32K tokens when the
target shared little wording with the question. Chroma's
[Context Rot report](https://www.trychroma.com/research/context-rot) (July 2025,
18 models) found degradation with length even on simple tasks, and better
results from focused inputs; it is a vendor report. None tests
whole-thesis consistency checking.

### Teaching advice

Pat Thomson's [revising a thesis chapter](https://patthomson.net/2018/10/15/revising-a-thesis-chapter/)
asks whether a chapter follows from the previous one, whether back-references
work, whether "code words" are defined, and whether the conclusion meets the
stated purpose and anticipates the next chapter: big picture before typos.
Rachael Cayley's [reverse outlines](https://explorationsofstyle.com/2011/02/09/reverse-outlines/)
number paragraphs, record each topic, and test logic and proportion; in a 2020
reply she limits the method to "no more than a chapter" and suggests a detailed
contents list above that. Dunleavy's
[Authoring a PhD](https://api.pageplace.de/preview/DT0400.9780230802087_A29449819/preview-9780230802087_A29449819.pdf)
(publisher preview only) separates thesis macro-structure from chapter
micro-structure and notes that a papers-based thesis still needs "a consistent
style and presentation across your papers." Kamler and Thomson's book was not
opened.

### Implications for Sopa

- Work chapter by chapter. Keep a short register of defined terms,
  abbreviations, numbered claims, and cross-reference targets, and check each
  chapter against it.
- Offer a paragraph-level reverse outline per chapter and a contents-level
  outline for the whole.
- Check that each conclusion answers its chapter's stated purpose and that
  forward and back references resolve.
- Do not claim whole-document consistency from one long pass; name what was
  re-read and what was not.

## Spanish academic and professional writing

### Official norms

FundéuRAE, advised by the RAE, treats [dequeísmo](https://www.fundeu.es/recomendacion/dequeismo/)
(updated March 2026) and [queísmo](https://www.fundeu.es/recomendacion/queismo/)
(updated February 2026) as inadvisable. Citing the Diccionario panhispánico de
dudas, it offers a test that works in many cases "aunque no siempre": replace
the *que* clause with *esto* or turn it into a question. Verbs such as
*informar*, *avisar*, and *dudar* accept both forms; with *presumir*, *de*
changes the meaning. The RAE's own DPD pages returned a bot challenge.

### Guides and disputed points

Guides disagree on grammatical person. Muñoz-Alonso's
[UCM note on yo, nosotros and se](https://www.ucm.es/data/cont/media/www/pag-135809/13%20el-tono-de-la-tesis-doctoral.pdf)
reports divided opinion and says impersonal phrasing tends to produce longer,
more complex sentences that are harder to read; it allows mixing forms by
function. The [UAB guide by Arnau Sabatés and Sala Roca](https://ddd.uab.cat/pub/recdoc/2023/274378/conredcie_a2023.pdf)
(May 2023) prefers impersonal forms in empirical sections, first person for
motivation and in qualitative work, and short, clear sentences. Neither
supports a rule that Spanish academic prose needs longer sentences than
English.

Passive voice as an anglicism is contested. Segura in
[Panace@ (2001)](https://www.tremedica.org/wp-content/uploads/n3_Segura.pdf)
says *ser* + participle passives copied from English go against Spanish usage
and prefers active or *se* forms. He accepts the passive for unknown agents or
variety and also flags overused *estar* + gerund.
[Gámez and Cuñado (2019)](https://lalinternadeltraductor.org/n19/incorrecciones-traduccion-juridica.html)
dispute the frequency claim for legal texts, citing Spanish legal-language
studies rather than a direct comparison. Both are practitioner essays.

### LLM evidence

No study of LLM quality or homogenisation in Spanish academic writing was
found. English findings are mixed. [Gude et al. 2026](https://arxiv.org/abs/2605.06030)
found newer instruction-tuned models less syntactically and especially less
lexically diverse in news text. [Kendro, Maloney and Jarvis](https://arxiv.org/abs/2508.00086)
found ChatGPT outputs differed from human texts on all six lexical-diversity
dimensions, with newer models diverging most. [Kawasaki](https://arxiv.org/abs/2602.09346)
found ten LLMs judged Spain's vocabulary best among 21 Spanish-speaking
countries; it measured judgements, not generation.

### Implications for Sopa

- Correct clear queísmo and dequeísmo. Leave verbs with accepted variation, and
  explain a meaning change such as *presumir de*.
- Keep Spanish *se* constructions unless the venue or supervisor asks for first
  person; English plain-language advice does not transfer automatically. Keep
  person consistent within a section.
- Treat *ser* + participle and *estar siendo* as candidates for review, not
  errors.
- Keep the author's national variety; do not normalise toward Peninsular
  vocabulary.
- Split a long Spanish sentence only where agreement or reference becomes
  unclear.

## Sources not accessed

COPE's text-recycling pages and Moskovitz's 2021 terminology article in Learned
Publishing returned 403; COPE appears here only through the O'Boyle editorial.
APA's plagiarism web page was blocked, so its PDF guide was used. The RAE DPD
entries, Kamler and Thomson's book, the full Dunleavy book, and EndNote
documentation were not opened.

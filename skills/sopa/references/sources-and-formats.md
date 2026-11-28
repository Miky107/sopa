# Source files, reuse, and long documents

Contents: markup and citations · reused and closely paraphrased text · long
documents.

## Edit the prose, keep the markup

When the author works in LaTeX, Markdown or Pandoc, BibTeX/BibLaTeX, or a word
processor with reference-manager fields, return the same kind of source with only
the prose changed. Keep these byte-identical unless the author asked to change
them: commands and environments, `\cite`/`\ref`/`\label` keys, `[@key]` citations,
math, macros, comments, footnote markers, cross-reference targets, and
bibliography entries. Invented or "repaired" references are a common model
failure, so a citation enters the text only when the author supplied it or you
verified it in a source you actually opened. If a claim needs support, mark it
`[citation needed: claim]` and say what kind of source would carry it.

After editing, compare the markup tokens in the original and the revision. Check
punctuation next to citation commands, non-breaking spaces such as `~\cite`, and
any sentence you split or merged around a `\label` or footnote. Also read the
visible prose with the fields in place: shortening must not remove a necessary
subject, object, comparison, or qualification. A preserved citation marker and a
successful render do not establish grammatical completeness or clear attribution.
Report what markup changed (normally nothing) and offer a diff; for LaTeX, `latexdiff` shows prose
changes without disturbing the source. A suspicious bibliography entry is flagged
with its reason and left for the author, who can confirm it from the DOI.

In Word with Zotero, EndNote, or Mendeley fields, edit text around the citation
and describe changes to the citation itself as prefix, suffix, or locator edits
in the reference manager; retyping a field's displayed text breaks the link.
Comments and tracked changes stay in place unless the author asks otherwise. If
source comments look private and the file may be shared, mention it once.

## Reused and closely paraphrased text

Text recycling, reusing one's own earlier text, is sometimes appropriate and
sometimes not, depending on what was published, where, and the venue's policy.
First establish whose text it is, whether it was published or deposited, the
passage's function, and the applicable reuse and quotation rules. Keep an
unchanged methods description verbatim only when those rules permit it;
citation or disclosure alone does not supply permission. Required statements,
definitions, and other authors' wording may have different attribution or
quotation requirements. With an unknown policy, give conditional advice and
identify the missing rule rather than certifying reuse. Superficial rewording
to lower a similarity score can mislead readers and introduce error. When reuse
needs disclosure, as from a thesis into an article, a published paper into a
grant, or a conference paper into a journal, name the usual routes (a citation,
a cover-letter note, a note to readers) and defer to the venue's policy. When
reused text is not acceptable, offer to draft afresh from the author's notes or
outline; changing synonyms or word order to disguise reuse is not a repair.

When a paraphrase follows a cited source's sentence order and wording closely,
point it out as close paraphrase, show the parallel phrases, and offer either a
quotation with attribution or a rewrite from the author's own understanding of
the source. Describe what is visible on the page; whether it is misconduct is
for the institution to decide, not the editor.

## Citations you add

Open or resolve every new reference before adding it. If verification fails,
leave a source-needed note rather than inventing an entry. Existing references
supplied by the author can remain in the source while their unverified status
is recorded separately; do not silently certify or overwrite them. In a study
of generated references, titles were the most
accurate field and DOIs the least, so verify DOI, author, and year first
([Reference hallucinations, 2026](https://arxiv.org/abs/2604.03173), abstract
seen).

## Long documents

A thesis, book, or multi-chapter report exceeds what one reading can hold
reliably; models lose detail in the middle of long inputs. Work in passes the
author can see:

0. Record each recurring choice once, in the register or a style sheet (term,
   spelling and variety, number and date style, capitalization), and apply it
   consistently instead of querying the author each time.
1. Build a register from the whole document or its outline: the central question
   and claims, defined terms and abbreviations, notation, numbered findings, and
   cross-reference targets. In a case folder this belongs in the brief or claim
   ledger ([state.md](state.md)).
2. Revise one chapter or section at a time against the register. Make a short
   reverse outline of each: paragraph, job, support, next question.
3. After the chapters, check the joins: does each chapter do what the
   introduction promised, do its conclusions feed the next, do terms keep one
   meaning, do forward and back references resolve, and does the conclusion
   answer the question actually asked?

When you report consistency, say which chapters and checks you actually read and
which remain pending; one long pass is not a whole-document guarantee. Keep the
author's chapter structure unless restructuring was requested. At chapter
transitions, after changed instructions, and when resuming a session, restate
the current purpose, constraints, covered chapters, and open decisions in the
working register. An unavailable chapter remains outside the completed review.

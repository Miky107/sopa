# Plain language and accessible writing: sourced record

Accessed 12 November 2026 UTC. This is a bounded record of standards and
practical guidance, not a systematic review. Each source is labeled by how much
was actually opened: **full** (whole page returned), **partial** (page or section
returned in part, or the fetch summarized it), or **snippet-only** (seen only in
search-result text). A snippet-only source is a lead, not support. Fetched pages
were summarized by a fetch tool, so no wording below is a verbatim quote unless
shown in quotation marks.

## Sources actually opened

| Source | What was actually read | Writing implication | Limit |
| --- | --- | --- | --- |
| [Digital.gov plain-language guide](https://digital.gov/guides/plain-language) (the former plainlanguage.gov guidelines address redirects here) | Partial. Only the index page: it defines plain language as "content that is clear and easy to understand," cites the Plain Writing Act of 2010, and links four guides (principles, writing, design, testing). | Write for a named audience; treat testing as part of the work. | The detailed federal guidelines were not read; the page says its content was adapted from PlainLanguage.gov. |
| [WCAG 2.2 SC 3.1.5 Reading Level (AAA)](https://www.w3.org/WAI/WCAG22/Understanding/reading-level.html) | Partial (fetch summary). Text needing more than lower-secondary reading ability should come with a summary, illustrations, spoken or sign version, or an easier version; proper names and titles are set aside. | A summary or alternative form can be a remedy when the full text must stay hard. | AAA is not a baseline requirement. The page says the working group found no practical way to test whether the clearest language was reached, so schooling level is a proxy. "No technique will help all users." |
| [WCAG 2.2 SC 3.1.3 Unusual Words (AAA)](https://www.w3.org/WAI/WCAG22/Understanding/unusual-words.html) | Partial (fetch summary). A mechanism to find the meaning of words used in an unusual or restricted way, including idioms and jargon; techniques include inline definitions and glossaries. | Define a specialist term at first use or link to a definition; avoid idioms where a reader may take them literally. | Targets a defined audience judgment. The fetch did not return SC 3.1.4 (abbreviations), so nothing is claimed about it. |
| [WCAG 2.2 SC 2.4.4 Link Purpose (In Context), Level A](https://www.w3.org/WAI/WCAG22/Understanding/link-purpose-in-context.html) | Partial (fetch summary). Link purpose should be clear from its text or its programmatically determined context; same destination, same text. | Name the destination in the link text; avoid bare "here". | A markup and web rule; it says nothing about prose quality generally. |
| [W3C COGA, Making Content Usable for People with Cognitive and Learning Disabilities](https://www.w3.org/TR/coga-usable/) | Partial. First 100,000 of about 470,000 characters: Objective 3 (clear and understandable content) and its pattern titles (word choice, sentence structure, formatting, summaries, explaining implied meaning). | Prefer literal wording, short chunks, a summary for long content, and avoiding double negatives and nested clauses. | A 2021 Working Group Note describing itself as a draft that may be replaced and not expected to become a Recommendation. Pattern detail and the test questions (section 5.5.3) were not read. The note says to test with real users. |
| [W3C WAI alt-text decision tree](https://www.w3.org/WAI/tutorials/images/decision-tree/) | Partial (fetch summary). Empty alt for decorative images or text duplicated nearby; functional alt for links and buttons; a brief description when the image adds meaning; complex graphs need the same information elsewhere on the page. | Decide what an image contributes before describing it; put essential graph content in the text. | The tree does not cover every case, and the full Images Tutorial was not read. |
| [WebAIM, Designing for Screen Reader Compatibility](https://webaim.org/techniques/screenreader/) | Partial (fetch summary). Users move by heading, link and table cell; headings should outline the content; link text should make sense out of context; images without alt are skipped. | Use real headings, lists and descriptive links so linear and out-of-context navigation works. | Last updated April 2017, so some details may be dated; it defers alt-text detail to other pages. |
| [Crossley, Allen and McNamara (2011), Reading in a Foreign Language 23(1)](https://files.eric.ed.gov/fulltext/EJ926371.pdf) | Partial. Abstract, framing, methods and results were read from extracted PDF text. On 300 texts written for second-language learners at three levels, Flesch-Kincaid Grade Level classified 49.3% correctly and Flesch Reading Ease 44.3% (chance 33.3%); the Coh-Metrix L2 Reading Index scored 59%. | A formula score is a rough classifier of text level, not a verdict; a model built on deeper features did better but still missed about two in five. | Learner texts and text-level classification, not a measure of reader comprehension; the paper's own framing is that the formulas were designed for academic texts and are less accurate for L2 readers. Discussion not fully read. |

## Opened but not used as support

- iso.org (ISO 24495-1 page and the online browsing platform) returned HTTP 403.
- The 2023 British Dyslexia Association style guide PDF returned HTTP 403.

## Snippet-only leads (not opened; do not cite as support)

| Lead | What the search snippet said | Status |
| --- | --- | --- |
| ISO 24495-1:2023 (plain language, governing principles and guidelines) | Not seen at all; nothing is claimed here about its principles or definition. | Unverified. Read the standard or an official summary before citing. |
| British Dyslexia Association style guide (2018, 2023) | Snippet summary: sans-serif fonts, 12-14 pt, left alignment, short direct sentences, avoid underline, italics and block capitals. | Snippet-only. A secondary summary, not the guide. |
| Comparative study of dyslexia style guides (ResearchGate) | Title only. | Not opened. Whether the guide's rules improve reading for dyslexic readers is therefore not established here. |
| Studies of readability formulas (EFL learners, Flesch-Kincaid robustness, Bethel thesis) | Snippets reported weak correlations with reader judgments, a claim that simplifying to improve a score can hurt comprehension, and that formulas use surface features. | Snippet-only; the figures in them were not checked. |

## What this record supports for Sopa

- Plain language is defined by the reader's ability to find, understand and use
  the content, which means the audience must be named before the text is judged.
  The Digital.gov page frames testing as a step; this record did not read how.
- Structural aids are well attested as practice: descriptive headings, real lists,
  descriptive link text, defined terms, a summary for long text, and a stated
  purpose for each image. They rest on W3C techniques, not on outcome trials.
- A readability score may be reported as a rough surface signal about word and
  sentence length. It must not be presented as proof that readers understood.

## What is not established

- Readability scores do not measure comprehension. The one study read here tested
  classification of text level, and its accuracy was under 60% even for the best
  index. Optimizing a score may change text without helping a reader.
- Whether any specific font, spacing, color or layout rule helps dyslexic readers
  was not verified from a primary or study source here.
- Accessibility or cognitive-accessibility claims about a given text need testing
  with the intended readers, including readers with disabilities, and with the
  assistive technology they use. Following a checklist does not show that.
- WCAG AAA criteria and the COGA note are not conformance requirements for an
  ordinary document. The ISO 24495-1 contents are unknown to this record.
- No rule here is language-specific. Syllable-based formulas and word-list advice
  were not validated across languages; do not apply a threshold from one language
  to another.
- Nothing here shows that Sopa output is more readable or accessible than a
  baseline, or that a model pass substitutes for a reader.

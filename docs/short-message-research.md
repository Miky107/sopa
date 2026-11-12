# Short messages: emails, chat messages and short posts

Accessed 12 November 2026 UTC. This record covers what could actually be opened
about writing emails, instant messages and short posts. It supports guidance in
the [research index](research.md) without adding a template, a length quota or a
quality score. No study was reproduced. Access status is stated per source:
**opened-in-full** (page read through the fetch tool), **abstract-only**, or
**snippet-only** (web-search result text, not the page). Snippet-only rows are
leads, not evidence. The Cardon and Coman article itself was not opened.

## Sources and what they support

| Source | Status / what was actually read | Writing implication | Limit |
| --- | --- | --- | --- |
| [ScienceDaily summary, 12 Aug 2025](https://www.sciencedaily.com/releases/2025/08/250811104226.htm) of Cardon and Coman, *International Journal of Business Communication* 2025 (DOI 10.1177/23294884251350599) | Opened in full (press summary, not the article). Survey of 1,100 professionals shown messages at low, medium or high AI assistance; the tested message was congratulatory. Reported: sincerity of supervisors 83% at low assistance vs 40-52% at high; professionalism 95% vs 69-73%. Light editing was generally acceptable. | For relational messages (praise, thanks, empathy, feedback), keep the sender's own words and use assistance for light edits only; transactional or informational messages tolerate more assistance. | Secondary summary; perceptions from a survey, not measured trust or outcomes. The summary omits demographics, how assistance levels were produced and statistics. Advice for other message types is the summary's suggestion, not a tested result. |
| [Kooti et al., WWW 2015, arXiv 1504.00704](https://arxiv.org/abs/1504.00704) | Abstract-only. More than 2 million users, 16 billion emails. As load rises, users reply to a smaller fraction, with shorter replies; responsiveness stays intact and may be faster. | Heavy-load readers answer fewer and shorter; a message that is easy to answer briefly fits that behavior. | Yahoo Mail (mostly personal mail), pre-2016. Abstract does not establish that shorter outgoing messages get more replies. Reply-time and length correlations quoted by search summaries were not read. |
| [Kruger, Epley, Parker and Ng 2005, JPSP 89(6)](https://doi.org/10.1037/0022-3514.89.6.925) | Snippet-only (search summary). Reported there: senders predicted 78% tone accuracy, readers achieved 56%; attributed to egocentrism. Full text and the Semantic Scholar page were not opened (403). | Do not assume sarcasm, humor or irritation survives plain text; say the intended tone in words. | Figures unverified against the paper; 2005 email, student sample, statements not workplace messages. |
| [Danescu-Niculescu-Mizil et al., arXiv 1306.6078](https://arxiv.org/abs/1306.6078) | Abstract-only. Corpus of requests annotated for politeness; classifier using lexical and syntactic cues (indirection, deference, impersonalization, modality); polite Wikipedia editors more likely to win elections, but less polite once elevated. | Politeness is partly carried by identifiable wording choices, so a request can be made polite without length or filler. | Wikipedia and Stack Exchange requests, not email or chat. Says nothing about how much politeness a given relationship needs. |
| [NN/g, Emojis in Email Subject Lines (2020)](https://www.nngroup.com/articles/emojis-email/) | Opened in full. Two studies of ecommerce marketing email: 13 stimuli, about 53-54 per group; negative sentiment 1.02 with emoji vs 0.81 without (reported as a 26% increase); trust 3.51 vs 3.43 (no significant difference); inbox-choice study with 55 and 58 per group. | Decorative symbols in a subject line are not shown to help and may cost goodwill, at least for commercial mail. | Marketing email only; stated rather than actual opening; emoji type and number uncontrolled; the article itself is inconsistent about stimulus count (13 vs 14). Gives no subject-length guidance. |
| [NN/g, Email Subject Lines (2014)](https://www.nngroup.com/articles/email-subject-lines/) | Opened in full. Recommends no more than 40 characters visible, key information first, descriptive over generic. Basis: "user research with hundreds of emails" and user comments. | Put the distinguishing content in the first words of the subject so it survives truncation. | Newsletter and marketing context; no participant counts or quantitative results; the 40-character figure is a recommendation, and display limits vary by client and date. |
| [NN/g, Inverted Pyramid](https://www.nngroup.com/articles/inverted-pyramid/) | Opened in full. Argues for conclusion first because it aids comprehension, lowers interaction cost and serves skimmers. Cites no figures. | Supports leading with the point or the ask as a reasoned convention. | Web-article guidance with qualitative claims; not a test of emails or chat; evidence it links to was not followed. |
| [RFC 5322 section 2.1.1](https://www.rfc-editor.org/rfc/rfc5322.html#section-2.1.1) | Section opened (first 100,000 characters read; rest of the document not read). Lines MUST be at most 998 and SHOULD be at most 78 characters, to avoid truncation or bad wrapping in some displays. | For plain-text email, avoid hard-wrapping inside paragraphs where the client reflows, and keep any manual wrap at or under 78. | A transport specification, not reader research. It does not say what is easier to read. |
| [RFC 3676 (Format=Flowed)](https://www.rfc-editor.org/rfc/rfc3676.html) | Abstract, introduction and section 4.2 read via the fetch tool. Trailing space marks soft line breaks; generating lines SHOULD be 78 or fewer, suggested wrap at 72 or fewer. | Plain text can still reflow and quote cleanly when the client supports flowed text. | Depends on client support; says nothing about tone or structure. |
| [Microsoft SIGIR 2017 enterprise reply study](https://www.microsoft.com/en-us/research/wp-content/uploads/2017/04/sigir17a.pdf) | Attempted; the fetch returned unreadable binary PDF. A search summary quoted reply rates by word count, which is not used here. | None drawn. | Not opened; no claim here depends on it. |

## Evidence by question

**Action-first and one-ask structure.** The only opened source for front-loading
is NN/g's qualitative argument for web pages. No opened source tests whether
stating the request first, or limiting a message to one request, changes reply
rate, reply speed or compliance in email or chat. Writing implication: leading
with the point is a defensible convention, and a single clear ask is easier to
answer, but both are reasoned design choices here, not measured effects.

**Informational versus relational messages and AI assistance.** The one opened
source (a summary) separates routine, informational messages from relationship
messages, and reports that perceptions of sincerity fell with heavier
assistance for a congratulatory message. Implication: label the message's job
before deciding how much to rewrite; keep personal praise and empathy in the
sender's voice. It does not show readers can detect assistance, that undisclosed
assistance harms outcomes, or that the pattern holds for peers, customers or
chat.

**Tone and politeness in text.** The tone-misreading finding was seen only in a
search snippet. The politeness paper supports that politeness has lexical
markers, using abstracts only. Implication: state intent explicitly rather than
rely on punctuation, emoji or phrasing to carry it. Neither source establishes a
rule for how formal a message should be.

**Email overload and length.** The Kooti abstract shows reply behavior changing
with load. It does not give a target length, and the opened sources do not
support a word limit. Implication: cut what the reader does not need to act on;
do not impose a number.

**Subject lines.** NN/g supports specificity and putting the key words first,
with a visible-length caution that is client-dependent. The emoji study shows no
open-rate benefit in marketing mail. Nothing opened covers subject lines on
person-to-person workplace mail.

**Plain-text conventions.** RFC 5322 and 3676 establish only line-length and
reflow mechanics. Signature, quoting and greeting conventions were not sourced.

## Not established

- That putting the request first (BLUF or similar) improves reply speed, reply
  rate or task completion: no figure was found, and none is claimed.
- That one ask per message beats several, or that any word count is optimal.
- That readers can identify AI-assisted messages, or how heavily assisted
  chat messages and short posts are judged: the summary tested one email type.
- Any effect of greeting, sign-off, politeness phrases or emoji in chat and
  social posts; the only emoji evidence is marketing-email subject lines.
- That the 40-character subject limit or the 78-column wrap suits current clients.
- The Kruger et al. figures, until the paper itself is read.
- Anything about short posts on public platforms: no source on them was opened.

## Not opened

The Cardon and Coman journal article; the full Kooti paper; the Kruger et al.
paper (403 on the aggregator, snippet only); the full politeness paper; the
Microsoft SIGIR PDF (unreadable); RFC 5322 beyond section 2.1.1; any source on
short public posts.

# Attention, narrative control, and what separates model prose from professional prose

Research update: 12 November 2026 UTC. Selected source review plus a review of
local writing sessions; not a systematic survey. Two kinds of reading are kept
apart below: sources the coordinator opened and checked, and sources opened only
by delegated research passes and not rechecked. Craft advice from screenwriters
and novelists is practitioner opinion. No source here measures what makes an
application, report or message succeed.

## Question

The author reported that in real sessions the hardest part was not correctness
but getting a reader to keep reading: the opening, the thread through the text,
control of what the reader learns when, and something unexpected. The question
was what local sessions show, what research says about model prose against
professional prose at that level, and which craft practices from screenwriting
and fiction transfer to nonfiction without inventing content.

## Local sessions

About 155 transcript files were inventoried across two clients. Most were
software work. Five sessions in one client and one in the other were real
writing work on applications and were read in depth. Quotations, names and
identifying details stay outside the repository, as in
[the earlier trajectory review](trajectory-review-2026-11-09.md).

Recurring objections from the author, paraphrased:

- the letter is correct but would not convince a reader who has seen a thousand
  of them, and nothing distinguishes it;
- the opening does not catch attention, or follows a structure other than the
  one the author asked for;
- the text reads as generic, or it is unclear what is new for this audience;
- after simplification the author lost the thread of their own text;
- the review was too lenient: asked to read as the recipient, the reader would
  not have been persuaded.

What the drafts had done in those cases:

- opened with credentials, programme names or project names;
- treated "fact-checked and clear" as "persuasive";
- removed the episode that showed judgment (acting on a mentor's feedback)
  while tightening;
- wrote "why this programme" and future-goal paragraphs that any applicant
  could sign;
- let one small example carry the whole argument;
- replaced the author's stated order (a real problem, their experience, the
  scope of the event, their goals) with another;
- rewrote the opening several times without addressing the objection;
- supplied a research question the author did not own;
- opened on a mechanism that needs expertise the reader lacks.

What was accepted: an opening on a problem the reader recognizes without
knowing the applicant, with the applicant entering through their own work on
it; keeping the judgment episode; a review in a named reader's position that
judged persuasion separately from facts; checking the form's actual questions
and audience first.

Six sessions by one author are a prompt for checks, not evidence of how often
these failures occur.

## Model prose against professional fiction

Opened and checked by the coordinator (results sections or full HTML):

| Source | What was compared | Reported result | Limits |
| --- | --- | --- | --- |
| [Chakrabarty et al., CHI 2024](https://arxiv.org/abs/2309.14556) | 12 New Yorker stories and 36 stories from GPT-3.5, GPT-4 and Claude v1.3; 10 expert judges, three per story; 14 binary craft tests | Average pass rate 84.7% for New Yorker stories against 8.7%, 27.9% and 30.0%. Rhetorical complexity (subtext) 88.9% against 2.8%, 11.1%, 5.6%. Narrative ending 91.7% against 8.3%, 19.4%, 33.3%. Narrative pacing 94.4% against 8.3%, 52.8%, 61.1%. Originality in form 63.9% against 2.8%, 8.3%, 0.0% | 2023 models; 48 stories; mean Fleiss κ 0.41; fiction only |
| [Tian et al., EMNLP 2024](https://arxiv.org/abs/2407.13248) | 819 Wikipedia film synopses and paired GPT-4 synopses | "Riches to rags" arcs 14.6% human, 1.3% GPT-4; "rags to riches" 4.4% and 13.0%. Major setback and climax arrive earlier in GPT-4 text; arousal lower and valence more positive, the gap widening after the midpoint. Supplying turning points raised "best for suspense" choices from 7.9% to 48.3% and 46.1% | Synopses, not finished prose; one model |
| [Sui et al., COLM 2026](https://arxiv.org/abs/2604.09854) | 261 New Yorker stories and 320 stories from ten models; a model forecasts the ending from growing prefixes | Mean failure-to-forecast rate 0.765 human, 0.630 model; late in the story 0.607 against 0.215; inflection rate 0.200 against 0.106. The same model stories scored above the New Yorker ones on a standard quality rubric (81.9 against 78.6) | Generator and judge are models; human check on six stories (ρ 0.657); authors call unpredictability necessary, not sufficient |
| [StoryScope](https://arxiv.org/abs/2604.03136) (v6) | 10,272 prompts, one human story and five 2026 models each | Narrator states the theme 77% model, 52% human; no subplot 79% against 57%; morally ambivalent protagonist 38% against 59%; resolution by inner acceptance 47% against 27%. Emotion shown through bodily sensation 81% model against 38% human; explicit emotion labels 8% against 29% | Features extracted by a model; fiction |
| [Lee et al.](https://arxiv.org/abs/2503.20062) | About 30,000 applicants' admission essays and model essays | Model essays are linguistically distinct and more alike than human essays; demographic prompting did not close the gap | Abstract only; measures similarity, not reader judgment |

Opened only by delegated passes, not rechecked: Xu et al. (PNAS 2025,
abstract), Marco et al. (EMNLP 2024), Chakrabarty, Laban and Wu (CHI 2025;
shares of expert edits: awkward phrasing 28%, sentence structure 20%, redundant
exposition 18%, cliché 17%), Chakrabarty, Ginsburg and Dhillon
([arXiv 2510.13939](https://arxiv.org/abs/2510.13939)), Porter and Machery
(2024), Doshi and Hauser (2024), Harel-Canada et al. (2024, abstract) and
van Nuenen ([arXiv 2604.22142](https://arxiv.org/abs/2604.22142), abstract).

What these do not support:

- "Models tell instead of showing" as a blanket claim. StoryScope found the
  reverse for emotion: models overuse bodily sensation and humans label
  emotion more. What recurs is stating the theme and resolving everything.
- Any claim about openings, hooks or stakes. No comparison of first sentences
  was found.
- Any claim about how admissions or hiring readers judge model-written
  applications. None was found.
- "Readers prefer human text." Lay readers in the delegated sources preferred
  model text or could not tell it apart; the expert advantage appeared with
  expert judges and prompted, not fine-tuned, models.

The stable finding across the checked sources is narrower: model narratives
drift toward the positive and the resolved, lose setbacks, and become easy to
forecast, while scoring well on surface quality. That is the basis for the R6
label and patterns P34 and P35 in `skills/sopa/references/patterns.md`. Applying
it to letters and reports is a design inference.

## Craft sources

Opened and checked by the coordinator:

- Trey Parker and Matt Stone, NYU class visit, transcript on Speakola dated
  6 March 2014: between beats belongs "therefore" or "but"; "and then" marks a
  list of events. The skill states this as a relation (consequence or
  obstacle) and not as English connectives.
- Larry McEnerney, transcript of the lecture already recorded in
  [writing-craft-research.md](writing-craft-research.md): "If it's clear and
  useless, it's useless"; words such as "but", "however" and "anomaly" signal an
  unstable situation the reader has a stake in; readers can stop two paragraphs
  in.

Opened only by delegated passes: David Mamet's memo to the writers of *The
Unit* (who wants what, what happens if they do not get it, why now); Hitchcock
on suspense and surprise through a secondary blog; Vonnegut's rules; a García
Márquez Paris Review interview; John McPhee on the lead as a promise, through
Poynter; Roy Peter Clark's writing tools; Gopen and Swan (1990) on the stress
position, which says its principles are not rules; Loewenstein (1994) on
curiosity as an information gap; Brewer and Lichtenstein (1982, abstract);
Saunders's Guardian essay; the Tokarczuk and Ishiguro Nobel lectures, which
give a stance toward the reader and no checks.

Attribution cautions: "Don't tell me the moon is shining" is not Chekhov's
wording; the "Pixar rules" are Emma Coats's posts, not a studio document; a
Saunders line on escalation could not be verified. McKee, Sorkin, Wilder,
Munro, Didion, Gardner, Leonard, Williams, Zinsser, Franklin, Hart,
Klinkenborg, Ernaux and Chiang were not opened and are not relied on.

## What was applied

Design inferences, in `skills/sopa/references/writing.md` ("Hold the reader's
attention"), `review.md`, `delegation.md` and the skeptical-reader role:

- one line through the text, with parts joined by consequence or obstacle
  taken from the author's material;
- an opening on something this reader already cares about, tested by whether
  other authors could sign it, whether it needs knowledge the reader lacks,
  and whether the body pays what it promises;
- deliberate order of what the reader learns: outcome first where the reader
  acts on it, room for the turn, one case in full instead of five in outline;
- surprise found in the material (the setback, the cost, the changed mind),
  never added; setbacks and open questions kept at the author's strength;
- a reader pass that reports where it would stop, what it would repeat, what
  another author could have written, and whether it would do what is asked,
  apart from accuracy and clarity.

## What was not applied

- Withholding the main point for effect in texts read in order to act.
- Templates such as a three-act structure or a fixed beat sheet.
- Any rule that a message, report or application needs an anecdote, conflict
  or twist. The another-author test and the stop-point question apply; drama
  does not.
- Any claim that these checks raise acceptance or response rates. They have
  not been tested with readers.

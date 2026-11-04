# Instruction design for Sopa's own skills

Updated 3 November 2026 UTC. This focused review asks how Sopa's `SKILL.md`
files and references should be written, not what they should say about
writing. It is not a systematic review. Peer-reviewed findings, preprints, and
vendor guidance are kept apart, and only pages actually opened are cited. It
complements the local [instruction-force follow-up](instruction-force-followup-2026-11-03.md)
and the [editing-integrity record](editing-integrity-and-source-research.md).

## Local baseline

Measured in the working tree on 3 November 2026, with uncommitted changes
present: the two `SKILL.md` files and 14 references total 1,699 lines and
15,856 words. Case-insensitive counts are 137 "do not", 23 "never", and 5 "must
not"; 47 lines use "instead of" or "rather than". No labelled input-and-output
example, quotation block, or code block was found. Eight references exceed 100
lines without a table of contents: academic-writing, audience,
doctoral-applications, document-types, patterns, requirements, review, and
writing. These are counts, not quality judgements. A prohibition can be the
right form for a hard boundary.

## Sources actually inspected

| Source | Inspected content and access | Bounded use |
| --- | --- | --- |
| [Jaroslawicz et al., IFScale](https://arxiv.org/abs/2507.11538) (July 2025 preprint) | Abstract and HTML full text | 20 models given 10–500 keyword-inclusion instructions in a business report. Accuracy falls as density rises; the best model reaches 68% at 500. Decay is threshold-like, linear, or exponential by model. Omission dominates at high density, and primacy bias peaks around 150–200 instructions. The authors warn that results "may not generalize to other task types"; keyword inclusion is far simpler than editorial judgement. |
| [Laban et al., LLMs Get Lost in Multi-Turn Conversation](https://arxiv.org/abs/2505.06120) (May 2025 preprint) | Abstract | Over 200,000 simulated conversations across six generation tasks show an average 39% drop when a specification is spread over turns. The drop is mostly unreliability, and models that "take a wrong turn" do not recover. Tasks were underspecified on purpose. |
| [Jang, Ye, and Seo, negated prompts](https://arxiv.org/abs/2209.12711) (2022 preprint) | Abstract | On nine tasks, larger OPT, GPT-3, and InstructGPT models performed worse on negated instructions: inverse scaling. These are 2022 models, and the negation reverses the task itself rather than adding a side constraint. It shows negation was a weak point, not how current models treat "do not". |
| [Min et al., Rethinking the Role of Demonstrations](https://arxiv.org/abs/2202.12837) (EMNLP 2022) | Abstract | In classification and multiple choice, random labels in examples "barely hurt" performance; label space, input distribution, and format carried most of the effect. Examples transmit form strongly, so their surface features will be imitated. It is not evidence about long-form editing. |
| [Anthropic, Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) | Current page; sections on clarity, context, examples, long context, formatting, tool triggering, and migration read | Vendor guidance for Claude models, not a controlled study; numbers are reported without method. |
| [Anthropic, Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices) | Full page | Vendor guidance on skill structure; no evaluation data are published there. |

Harada et al.'s "Curse of Instructions" (ICLR 2025, OpenReview) returned a bot
challenge and is not used as evidence.

## What the sources establish

**Keyword compliance declines under IFScale's tested instruction load.** The
benchmark adds exact-word inclusion constraints to business reports; omission
predominates at high density, with different degradation curves by model. This
does not establish that shortening any editorial skill improves its decisions.
Laban et al.'s abstract reports lower performance in its simulated multi-turn
tasks, where requirements are progressively supplied. Neither result establishes
the cause of a particular Sopa failure.

**Examples steer form.** Min et al. show demonstrations shape output through
format and distribution even when their labels are wrong. Anthropic calls
examples "one of the most reliable ways to steer Claude's output format, tone,
and structure", recommends 3–5 that are relevant, diverse, and wrapped in
`<example>` tags, and warns that similar examples teach "unintended patterns".
The Skill guide says examples convey style and detail "more clearly than
descriptions alone", and its checklist asks for examples that "are concrete,
not abstract."

**Negation is older evidence; vendor advice favours stating the action.** Jang
et al. found negated prompts handled worse by larger 2022 models. Anthropic's
current guidance says "Tell Claude what to do instead of what not to do", and
shows "NEVER use ellipses" improved by giving the reason, after which "Claude
can generalize from the explanation." It also says Opus 4.5 and 4.6 are "more
responsive to the system prompt" than earlier models and may overtrigger. It recommends replacing
"CRITICAL: You MUST use this tool when..." with "Use this tool when...".

**Prompt style leaks into output.** Anthropic notes that prompt formatting
influences response style; removing markdown from a prompt reduces markdown in
the output. For a writing assistant, references in clipped lists may encourage
clipped prose.

**Skill structure.** The Skill guide treats the context window as "a public
good" and asks of each paragraph, "Does this paragraph justify its token cost?"
It assumes Claude "is already very smart". It recommends:

- a `SKILL.md` body under 500 lines;
- references one level deep, with a table of contents beyond 100 lines;
- consistent terminology and no time-sensitive statements;
- a default with an escape hatch rather than many options;
- checklists and validate-fix-repeat loops for fragile steps;
- evaluations built before the instructions, run against a baseline and on
  Haiku, Sonnet, and Opus;
- watching which files Claude actually reads and ignores.

**Long inputs go first.** For inputs over about 20,000 tokens, Anthropic
advises placing documents above instructions and the query at the end. It
reports gains of "up to 30 percent" in its own tests, without method.

## What remains advice or opinion

No public study tests reference files like Sopa's, with progressive loading and
editorial judgement. IFScale counts very simple instructions; how it maps onto
paragraphs of nuanced guidance is unknown. Evidence that prohibitions perform
worse than positive instructions in current models is mostly vendor advice;
Jang et al. predate current instruction tuning. The "3–5 examples", "500
lines", and "30 percent" figures are vendor rules of thumb. Hard boundaries,
such as never inventing a citation, may still be clearest as prohibitions when
paired with the replacement action and the reason.

## Implications for Sopa's reference files

1. **Put the few hard boundaries first, once, with reasons and replacement
   actions.** For example: "Use only references the user supplied or that you
   verified. When one is missing, insert `[citation needed: claim]`, because
   invented references are common in model output."
2. **Rewrite routine prohibitions as the action to take.** Instead of "Do not
   inflate claims", write "Keep the author's level of certainty; if a sentence
   needs a stronger claim, ask for the evidence." Keep "never" for true
   boundaries and drop capitals and stacked intensifiers.
3. **Add worked examples where judgement is hard.** Give two or three short
   input-and-output pairs per key reference: close paraphrase, a
   markup-preserving LaTeX edit, a Spanish *se* construction, a hedged claim.
   Vary their length and tone, label them as examples, and keep them out of the
   output register.
4. **Reduce what is active at once.** Load only the references a task needs.
   Put the highest-priority rules at the top of each file, merge duplicates
   across files, and cut rules a baseline run shows the model already follows.
5. **Add a short table of contents** to the eight references over 100 lines,
   and keep references one level deep.
6. **Use one term per concept** across `SKILL.md`, references, and review.
7. **Write references in the prose register Sopa should produce**, not in
   telegraphic lists.
8. **Restate the brief in long sessions.** At natural checkpoints, summarise the
   current task, constraints, and open decisions in a few lines rather than
   relying on early turns.
9. **Test each rewrite against scenarios.** Keep a small fixed set, run it with
   and without the changed reference and on more than one model, and record the
   result alongside the existing [validation records](validation.md).

## November 4 check against current local evidence

Reopened [IFScale v1](https://arxiv.org/html/2507.11538v1), sections 3.2,
4.1–4.2 and 4.9. Its five-seed runs include retries for keyword lists, short
refusals and reports rejected by a model coherence check. Keyword compliance and
coherence are different outcomes; the paper reports no clear coherence decline
for most tested models. Its numbers cannot be used as first-attempt reliability
estimates for Sopa's unretried sessions or as a target skill length.

Sopa's [compact-guide trial](../evals/results/compact-review-trial-0461-assessment.json)
did not improve aggregate cap compliance and was discarded. Some subjects still
skipped the shorter file. The [delivery-order trial](../evals/results/delivery-scope-trial-0461-assessment.json)
also established no incremental benefit. The narrower
[narrative-source change](../evals/results/narrative-connection-trial-0461-assessment.json)
was retained for observed fidelity differences, with its delivery failure kept
visible. These small development comparisons do not establish an optimal prompt
length or general superiority of more or fewer instructions.

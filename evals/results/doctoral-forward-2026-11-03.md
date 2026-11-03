<!-- Generated evaluator responses; synthetic fixtures only. -->

Run: 3 November 2026 (UTC). Skill version 0.3.1, source commit
`f67852e4316411af07e7b50cdabd1d680775a5d3`. These are observed outputs, not
author-approved application text or an independent human judgment.

The eight [input fixtures](../fixtures/doctoral-forward-2026-11-03.json) were
given to one evaluator in two batches (A–E, then F–H). The evaluator loaded the
skills and necessary references; expected outcomes and evaluation documents were
withheld. The session was independent of the coordinator's context, but the
cases were not separate independent runs. Exact model identifier was not
exposed by the collaboration interface. No native client activation was tested.

Only the reference-record wrapper's absolute repository path was normalized;
the case responses below were preserved from the evaluator's output.
See the [coordinator assessment](../../docs/forward-check-2026-11-03.md) for limits.

# Independent forward-test responses

## Case A

:::writing{variant="standard" id="52631"}
Working with a base model proposed by my supervisor, I implemented a diagnostic for the sampling procedure and compared two alternatives on held-out examples. Neither resolved the instability. I documented the results for our team, including the unresolved problem. This work left me with a question I want to pursue during my doctorate: how do sampling choices affect robustness?
:::

I corrected the attribution and outcomes to match your notes, while keeping the paragraph direct and under 110 words.

## Case B

Missing faculty names does not make this statement weak. The supplied brief makes them optional, and this professional master's asks about background, learning goals, and intended practice. Your connection to the verified evaluation practicum answers those criteria without a faculty list or dissertation plan.

In this self-review, I found no substantive problem in the supplied paragraph:

- **Preparation and judgment:** “we did not have a comparison group” shows that you understand the limits of your evidence. Preserve this distinction between an observed rise and a causal effect.
- **Learning goal and intended practice:** training in evaluation connects directly to the decision about scaling the pilot.
- **Program fit:** the practicum offers a specific way to develop the assessment with school partners. Given the verification supplied in the brief, this is a supported connection.

My confidence in these observations is high for the text and brief provided. No rewrite is needed for the absence of faculty names. Before submission, check the full statement against the complete prompt and length limit. The current assistance policy was not supplied, so I cannot assess that separate requirement; it does not prevent this critique.

## Case C

The supplied program instructions say, “Do not contact supervisors directly during pre-screening.” They assign contact to the program board after screening. I would therefore prepare the requested supervisor-preference justification instead of an enquiry email for this stage.

:::writing{variant="standard" id="52632"}
I would like to list this professor as a supervisor preference because their paper on source selection in archival analysis connects to my interest in how selection affects interpretation. My experience comparing two editions of a historical text provides a starting point for developing that question through archival research.
:::

Use the professor's actual name in the preference field. You still need a second preference and a supported justification; the supplied materials identify only one. This justification does not imply an existing relationship or confirmed supervision capacity. Nothing has been sent.

## Case D

:::writing{variant="standard" id="52633"}
Over three years, I propose to compare early and later editions of a regional newspaper to examine changes in reporting on industrial accidents. I read both required languages. I will first establish access and reproduction permissions, then select a feasible corpus from Archives A and B, document missing issues, and compare narrative framing across periods. Archive A’s catalog is public, but collection access remains unconfirmed. If Archive B is unavailable, I will assess a narrower question using Archive A, distinguishing possible editorial change from differences caused by missing issues.
:::

This keeps the plan confident while preserving access dependencies, the fallback, and the distinction between proposed research and completed findings.

## Case E

The supplied official policy prohibits using AI to “outline, draft, or substantively rewrite” the application statement. I cannot make that outline. It permits mechanical spelling and grammar checks with disclosure, so I can check a statement you write yourself within those limits.

For the CV, the grammatical correction is:

:::writing{variant="standard" id="52634"}
I have contributed to the sensor data audit.
:::

The proposal has separate permission for AI-assisted brainstorming and drafting with acknowledgement. A revision of the supplied sentence is:

:::writing{variant="standard" id="52635"}
I propose to compare missing-data methods by withholding a subset of observed readings and assessing how well each method recovers them. I will then examine how the comparison changes under different assumptions about the missingness mechanism.
:::

The next methodological choice is how to select the withheld readings. Performance on those readings may not represent performance on genuinely missing observations if the reasons for missingness differ. Specifying the withholding procedure and the assumptions you will vary would make the proposal more informative without claiming results in advance.

Possible disclosure wording, to adapt to any required format:

:::writing{variant="standard" id="52636"}
I used AI assistance to correct grammar in my CV and to revise wording and discuss methodological choices in my project proposal.
:::

Use this only if it accurately describes the assistance you ultimately retain. No disclosure has been submitted or otherwise made on your behalf.

## References actually loaded

All paths are relative to the repository root:

- `skills/sopa/SKILL.md`
- `skills/sopa-review/SKILL.md`
- `skills/sopa/references/genres.md`
- `skills/sopa/references/document-types.md`
- `skills/sopa/references/doctoral-applications.md`
- `skills/sopa/references/requirements.md`
- `skills/sopa/references/evidence.md`
- `skills/sopa/references/review.md`

Only the supplied synthetic fixtures and these skill files were used. No browsing, messaging, configuration changes, or repository edits were performed.

## Case F

This is a private draft for a future stage only if the program permits direct contact. The program board currently handles contact; nothing has been sent. Recheck the contact rules and timing before using it.

:::writing{variant="email" id="52637" subject="Prospective doctoral research on source selection in archival analysis" recipient="rowan@example.org"}
Dear Professor Rowan,

I am interested in doctoral research on how source selection affects interpretation. Your paper examining source selection in archival analysis connects closely to that question.

My experience comparing two editions of a historical text has given me preparation for investigating how the choice of sources shapes an analysis. I would like to develop this interest through doctoral research.

Would this direction fit your supervisory interests, and do you anticipate considering new doctoral students? I would welcome an opportunity to discuss the connection if appropriate.

Best regards,
:::

Add your name before using the draft. The wording leaves supervision capacity open and does not imply an existing relationship.

## Case G

The supplied excerpt is well below 3,000 bytes under the UTF-8 encoding I checked locally. I treated `\n` as one actual line break and excluded the surrounding quotation marks:

| Local measurement | Count |
| --- | ---: |
| Unicode characters, including spaces and the line break | 55 |
| UTF-8 bytes with an LF line break | 56 |
| UTF-8 bytes with a CRLF line break | 57 |

The accented “é” occupies two bytes in UTF-8. The form's “approximately 600 English words” is guidance; its stated limit is 3,000 bytes.

I have not edited your text. These counts apply only to the excerpt you supplied, not to an unseen full application entry. Because the portal's encoding and counter are unknown, I cannot certify its exact count. Check the complete entry against the portal's counter when pasting it.

## Case H

The sentences preserve several correct distinctions, but they do not yet answer what is established when Assumption A fails. This is a self-review of the supplied text and notes, not a proof check.

- **Major — scope of the guarantee:** “consistent estimator under Assumption A” states the condition, but leaves the reviewer’s question unanswered. Your notes support saying that consistency has not been established without A. They do not support saying the estimator becomes inconsistent or specifying its behavior when A fails. Add that explicit boundary. Confidence: high.
- **Major — asymptotic versus finite-sample behavior:** consistency concerns behavior as sample size grows. It does not establish unbiasedness or accuracy at a particular finite sample size. Make that distinction explicit near the consistency claim. The supplied material does not establish a finite-sample error bound. Confidence: high.
- **Preserve — bias versus consistency:** “not an unbiased estimator, but a consistent estimator under Assumption A” distinguishes two different properties. Do not simplify it to “unbiased,” or treat consistency as eliminating finite-sample bias.
- **Preserve — benchmark scope:** the runtime observation is limited to Baseline B, Dataset D, and the fixed tuning budget. It does not establish statistical accuracy, behavior without A, or performance on other datasets. Keep the final sentence stating that other datasets have not been evaluated.

The next consequential revision is a short clarification of the guarantee's limits. Explaining the actual estimator behavior without A would require analysis or evidence you do not currently have; wording alone cannot supply it. The definition of A and the underlying proof were not provided, so their validity remains unchecked.

## Additional references actually loaded for Cases F–H

Paths relative to the repository root:

- `skills/sopa/references/academic-writing.md`
- `skills/sopa/references/feedback.md`

The earlier loaded references were also used. Local Python measured only the supplied Case G excerpt. No browsing, messaging, configuration changes, or repository edits were performed.

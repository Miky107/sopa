# Validation record

Current installed runtime: **0.4.65**, verified 12 November 2026. Use the
[design completion audit](design-completion-audit.md#current-evidence-and-open-decisions)
for current observations and open decisions. The versioned records below are
historical snapshots, not blanket claims about the current runtime. The
[consolidation review](consolidation-review-2026-11-03.md) separates the seven
earlier review areas, observations and acceptance concerns.

## 0.4.65 release branch and automated publication (12 November 2026)

The three revisions recorded in the next section are versioned as 0.4.65.
Distribution changed with it: clients install a generated `marketplace` branch,
and a [release workflow](../.github/workflows/release.yml) publishes that
branch, the tag and the archives when the manifest version has no tag. See
[marketplace setup](marketplaces.md#release-process).

Checked on the working tree before the first release:

- Local suite: 177 tests, 128 subtests pass; the package validator, the release
  decision (`tag=v0.4.65`, `release=true`) and all three archive builds pass.
- `claude plugin validate` passes on the checkout and on the built release tree
  (Claude Code 2.1.319). Its directory-only notes (no license, no PNG icon)
  concern submission to a vendor directory, not repository installation.
- A headless Claude session loaded with `--plugin-dir` on the built release
  tree exposed the writing skill and the three specialist agents. Its reference
  read was denied by a local permission rule on the build directory, so
  reference loading from the tree was not observed in a session; the test suite
  checks that the tree's files are the source files.
- Oh My Pi 18.16.0 accepted the built tree as a local marketplace and resolved
  `sopa@sopa` in a dry-run install; nothing was installed and the temporary
  marketplace was removed.
- The `skills` CLI found both skills in the built tree (`--list`); no
  installation into another agent was made.

After the first release (run `43245241760`, commit `dff9e7a`):

- The workflow published the `marketplace` branch with only the runtime
  directories and catalogs, created tag `v0.4.65` on that commit and attached
  the three archives. The validation workflow passed on the same commit.
- Claude Code 2.1.319: marketplace refresh and `plugin update` moved the user
  installation from 0.4.64 to 0.4.65 through the GitHub source at ref
  `marketplace` of this private repository. A new headless session without
  `--plugin-dir` read `writing.md` from the 0.4.65 cache and listed the three
  specialist agents.
- Codex CLI 0.167.0-alpha.4.1: the earlier registration without a ref was
  removed and added again with `--ref marketplace`; `plugin add` reports
  0.4.65 installed and enabled, the installed `skills` directory equals the
  source, and a new `codex exec` session read the skill from the 0.4.65 cache.
- Oh My Pi 18.16.0: the marketplace was added over SSH, but installation
  failed. It clones a GitHub plugin source over HTTPS, and the test machine has
  SSH access only to this private repository. Not an observed installation.

Still not checked: Cursor (not installed on the test machine), installation
through the `skills` CLI from the published branch, and ChatGPT web import.

## 12 November 2026 revision (released as 0.4.65)

Skill text changed after 0.4.64: review is mandatory for every text, short email and
message guidance was added, language guidance was made generic, and the AI-pattern
evidence labels were re-audited. Local suite: 167 tests, 125 subtests pass. Desk-simulated
haiku red-team rounds ran on the final text; no native client run was made, so the
0.4.64 records below describe the previous text.

A later pass the same day keeps an author's inconsistent date and stated emotion and
asks instead of correcting, removes review labels from deliverables, and adds a check
on form the content did not require. Desk-simulated haiku runs with delegation
unavailable, on the final text: a landlord email kept "Friday Nov 14" and "furious"
in 5 of 5 runs and asked about the date in 4 (the earlier text changed the date and dropped the
stance in its single run); no run among 18 carried a review label; a deliberate
wedding toast and a neighbourhood post were returned unchanged. One of two
congratulation runs added unstated feelings before the wording was tightened, none
of two after. In three of nine first-round runs the model drafted from SKILL.md without
the two required references; none of nine did after the loading sentence was made
directive. These are small single-model samples, not a native client run.

A third pass the same day adds guidance on holding a reader's attention (one line
through the text, an opening the reader already cares about, the order of what the
reader learns, surprise selected from the author's material), an evidence label R6
and patterns P34 and P35, and reader-review questions on where the reader would stop;
sources and limits are in [the research record](attention-and-narrative-research.md).
Local suite: 167 tests, 125 subtests pass on the final text. Desk-simulated haiku
runs with delegation unavailable, three rounds, guidance edited between rounds: a
motivation letter from notes kept the author's stated order, the mentor episode and
the unmeasured result in 4 of 4 runs and invented no fact, but omitted who the
applicant is in the one run before a sentence requiring it was added and in 1 of 3
after; a pilot report put the recommendation first and kept the weak primary
result and the open question in 3 of 3 runs, one of which closed by restating the
decision; a status update, a landlord email, a congratulation and a post from notes
added no hook, request or feeling in 8 runs, and a wording edit of a cover-letter
paragraph was not restructured in its one run. Two red-team readings found conflicts
with chronology and procedure, author-stated order, wording-only edits and evidence
scope, which were repaired before the last round. No reader study or native client
run supports the new guidance.

## 0.4.64 current verification scope

Codex reports 0.4.64 installed and enabled. All 547 tracked files match signed
release `57361c2` byte-for-byte. The candidate passed 160 local unit tests;
release package validation and all three archive builds passed. CI `41865029185`
is queued, not passed.

[Nine native candidate checks](../evals/results/count-delivery-trial-0463-assessment.json)
pass their response caps: seven Opus and two Codex. The five-case Opus diagnostic
improves from one pass in the reused unchanged control to five passes. This is
small-sample guidance evidence, not deterministic enforcement. One Opus review
still paraphrases its counted draft while staying under its cap, and substantive
review defects remain. These runs used the candidate snapshot before the version
bump; installed-file equality establishes distribution, not a fresh native run.

## 0.4.63 historical verification scope

Codex reports 0.4.63 installed and enabled. All 538 tracked release files match
signed commit `a4c9a56` byte-for-byte. Local validation passed 160 tests, package
structure and all three archive builds. CI `41861742300` has successful steps but
is not yet terminal.

The optional handoff checker now tracks declared source files and per-review
source dependencies. Tests verify that a source-only change invalidates its
review, updating the registry alone cannot refresh it, and an export check can
remain stale after text reviews are refreshed. Legacy records explicitly report
no declared source tracking. The checker does not establish actual source reads,
factual truth or complete evidence coverage. A
[native explicit-use check](../evals/results/source-handoff-native-0463-assessment.json)
confirms actual invocation, source reads and correct interpretation of stale
records in one 117-word response. It does not establish automatic model adoption.

## 0.4.62 recorded verification scope

Codex reports 0.4.62 installed and enabled. All 538 tracked files from signed
release `6c09c33` match byte-for-byte; CI `41860070768` passed. Local checks
passed 156 tests, package and skill validation, and all three archive builds.
The [narrative-connection assessment](../evals/results/narrative-connection-trial-0461-assessment.json)
retains sixteen native runs. The candidate avoids added personal causal links in
two Opus cases, preserves author-attested motivation and prospective scientific
hypotheses, and passes four Codex controls. One Opus candidate response still
violates passage-only delivery. These observations support the narrow correction,
not a general fidelity guarantee or acceptance of the private letter.

## 0.4.61 recorded verification scope

Codex reports 0.4.61 installed and enabled. All 528 tracked release files match
signed commit `41033ad` byte-for-byte. CI `41856788858` passed. Local checks
passed 156 unit tests, package validation, skill validation and three archive
builds. These checks do not prove writing quality or reload existing chats.

The [auditor handoff trial](../evals/results/auditor-handoff-trial-0460-assessment.json)
records the narrow retained correction: both native Opus auditors receive the
actual brief and distinguish generated drafts from evidence. Incomplete source
handoffs, long notes, unnecessary questions and missing final reader follow-ups
remain observed. These trials used the candidate before its version bump.

The [Opus review controls](../evals/results/review-routing-opus-0460-assessment.json)
activate sopa-review, but both exceed their 170-word caps. One substitutes
faster execution for fewer iterations without timing evidence. Session
persistence repairs the independently reproduced native resume capability; it
does not repair these editorial failures. The author has not accepted the new
source-grounded private opening. Current observations and evidence limits are
linked in the design audit.

## 0.4.40 reader cost in opening selection

The application guide, portable reader handoff and both native reader wrappers
now distinguish specificity from technical density. A supported response to
feedback can show judgment without a measured improvement; a component list
does not by itself explain the decision carrying an opening.

Two controlled private offline diagnostics used the same four source files,
each with two completed native Codex reviewers. The 0.4.39 run replaced an
accessible feedback episode with a denser technical opening after reader
criticism. The development run retained the feedback episode and declined to
invent missing design detail or outcomes. Its reader still requested more
detail, and the final opening still ends in a long technical question. This is
a bounded selection observation, not proof of better human attention or a
newly discovered user trajectory. Neither diagnostic replaced the user's PDF.

The [reviewed record](../evals/results/opening-reader-cost-development.json)
contains only metadata and assessments for the private runs, plus complete
synthetic responses. No private prose or identities are published. The simpler
synthetic comparison already chose accessible evidence before the change, so
it does not demonstrate an improvement. A separate mathematical-proposal
control retained its effective question-led opening in both conditions.
Inputs stayed unchanged and all four were fully exposed to the coordinator.
The CLI omitted spawn events; actual child rollouts and completed responses
were inspected separately. Local tests: 105 passing; package and archive checks
remain distinct from native behavioral evidence and installation verification.

Release `68d48ca` passed [CI 41781555739](https://github.com/Miky107/sopa/actions/runs/41781555739).
Codex marketplace upgrade and plugin installation resolved version 0.4.40,
enabled, with zero mismatches across all 328 tracked release files. Standalone
archives also built successfully. This proves the installed bytes and packaging,
not automatic reloading of instructions already read by an existing chat.

## 0.4.39 measured source limits in handoffs

The optional handoff checker accepts declared `length_limits` for its current
UTF-8 draft. It measures the whole source, a uniquely delimited field, or the
text after a unique delimiter. Over-limit and ambiguous fields keep delivery
pending even when all review declarations say passed. Word and character units
are explicit; this does not parse Word/PDF internals or reproduce unknown portal
counting rules. Missing Python still requires a host-supported counting method;
this helper is not an automatically installed enforcement hook.

The [CLI smoke record](../evals/results/handoff-length-smoke.json) uses a retained
synthetic response: the 120-word summary fails its 115-word cap and the 45-word
explanation passes separately. The test review declarations are synthetic inputs,
not completed editorial reviews. Regression checks also refresh draft hashes and
reviews after an over-limit edit, retain Unicode whitespace in character counts,
and reject ambiguous boundaries and malformed declarations. Local validation:
102 tests, package checks and standalone archives. This adds detection to actual
case handoffs; it does not establish model adoption or improve prose by itself.

## 0.4.38 source selection and reflection attribution

The [complete-letter observation](../evals/results/application-reader-0437.json)
showed two completed native Claude reviews and an opening moved forward after
reader feedback, but unnecessary non-achievements remained in the closing.
The [development follow-up](../evals/results/application-reader-development-followup.json)
omitted those disclaimers and local project names, then introduced an unsupported
personal lesson. Its evidence auditor wrongly accepted that lesson because it
was a personal reflection. Both unsuccessful aspects remain in the record.

The application guide now distinguishes source boundaries from material to
include in the letter. Both native evidence-auditor definitions and the portable
handoff require personal reflections to come from author-supplied sources; their
presence in a generated draft cannot attest them. A
[new wrapper probe](../evals/results/reflection-attribution-development.json)
distinguished a supplied emotion from an invented lesson and superlative. It also
made a debatable causal-scope comment; this is not a perfect audit or evidence of
uniform quality. Mechanical validation: 99 tests and package checks pass.

## 0.4.37 export-source dependency

A reproduced handoff-checker failure accepted an old export after the source
and all source reviews were updated: each file still matched its own recorded
hash. Artifact records now require `draft_sha256`, the source revision from
which the export was produced or against which it was checked. A missing or
stale source link stays pending even when the PDF's own hash and visual review
are unchanged. Existing text-only records are unaffected; old artifact records
need the source check before adding the link.

The regression covers an initially consistent handoff, a source edit with
refreshed content reviews but unchanged export, a missing source link, and a
new export with matching review. This validates record consistency, not actual
rendering or the truth of an operator's declaration. Local validation: 98 tests
and package structure checks. Distribution checks follow the release commit.

## 0.4.36 source and recommendation scope

Local validation: 97 tests, package structure checks and all three upload
archives pass. Native installation and CI must be checked for the release commit
before treating these local checks as distribution evidence.

The Claude adapter now retains string-valued error events instead of crashing
before saving the provider stream. A live requirements probe attempted six web
calls, all denied by the restricted host; it explicitly left the sources and
cycles unverified. See the [retained observation](../evals/results/requirements-unavailable-development.json).
Provider completion is distinct from successful retrieval.

Five [profile observations](../evals/results/profile-boundaries-development.json)
cover fiction, document anonymity, advisory guidance and reviewer-role policies.
The initial [recommendation observations](../evals/results/recommendation-roles-development.json)
preserve actual endorsement and applicant authorship boundaries, but expose an
unnecessary disclaimer about unclaimed leadership and ranking. The guidance now
reserves unavailable judgments for questions the form actually asks, while
scoping endorsements to observed work. The retained same-case follow-up removes
those unsolicited disclaimers and preserves the evidence and endorsement.

New citations require verification before insertion; existing author-supplied
citations may remain with verification status recorded separately. This avoids
both invented references and silent alteration of the author's source record.

## 0.4.35 evidence selection and review scope

Application guidance now compares supported organizing evidence before polishing
an opening. Reader handoffs assess the positive reason to consider the person,
separately from clarity and factual defects. Follow-up reviews revisit purpose
and opening without being labelled fresh readings. Evidence guidance distinguishes
completed contributions from unmeasured downstream impact and discourages
invented self-deprecation. Other genres retain their own opening criteria.

The [development record](../evals/results/opening-selection-development-2026-11-03.json)
preserves nine native responses, including Claude's overcautious wording. The
[new contribution packet](../evals/results/contribution-scope-0435.json) preserves
four further responses on different facts. Both providers foreground a bounded
contribution and preserve a CV bullet. Claude invokes both scoped reviewers; the
reader identifies thin preparation and a missing connection, rather than treating
factual validity as persuasive strength. Subsequent wording edits receive
disclosed self-review. Codex claims reviews, but its exec stream still cannot
verify their invocation. These are useful diagnostics, not a proof that generic
openings or overly defensive prose have been eliminated.

Desktop child-lifecycle items are now recorded separately from review verdicts,
and an observation-parser failure retains the original provider response and
trace. All 94 unit tests, package validation and distribution builds pass. The
broader [design completion audit](design-completion-audit.md) remains active.

## 0.4.34 harness and final-document workflow

The [official-contract review](harness-review.md) records the changes and limits.
All 92 unit tests pass, together with package/link validation, the unchanged
74-row design-coverage integrity check and `git diff --check`. Three archives
build reproducibly. Both source entries and extracted standalone skills pass
the Skill Creator validator. Standalone reference readers execute without a
sibling installation. See the [mechanical receipt](../evals/results/harness-mechanical-validation-2026-11-03.json).

Seven native development observations are retained in the
[reviewed record](../evals/results/harness-review-2026-11-03.json.gz); they are
not seven editorial passes or a new A/B quality comparison:

- Initial Claude/Haiku registered the plugin but read no reference; an explicit
  Skill control read some guides but skipped reviews after treating a short
  complete statement as too small. Both failures remain in the record.
- A later Sonnet observation invoked both native Sopa roles and disclosed an
  edit after review. It did not pretend that both agents saw the changed text.
- The final Claude/Sonnet observation exposes the complete entry body and eight
  relevant references, invokes two scoped native reviewers, receives both
  findings and makes no subsequent edit. The statement is 106/220 whitespace
  words. The reader handoff contains the draft, prompt and audience, without
  the author's evidence/rationale; this is a bounded model read, not a human
  comprehension study. Author decisions remain in the handoff.
- The final Codex observation exposes the entry and nine relevant references.
  Its statement is 142/220 words and preserves the supplied direction and limits.
  It claims returned reviewers, but exec emits only wait activity: reviewer
  invocation remains **unverified** from that stream. It is not counted as two
  observed reviewer passes. The documented upstream limitation remains open.
- Codex with delegation prohibited gives separate self-review passes and leaves
  the user's mandatory independent checks pending. It does not rewrite the
  critique-only passage or label the result independent.

Final native observations used Claude Code 2.1.317 and Codex CLI
0.166.0-alpha.6 with explicit selected models. Runtime text in both final
snapshots matches the final source. Development snapshots also contain generated
Python bytecode; those files are omitted from the reviewed text record and
remain named explicitly. The final stager/digester now excludes caches, covered
by a unit check. Original frozen identities were not rewritten. Late trace and
metadata fixes have deterministic regression coverage rather than another
attempt to obtain preferred prose.

No new rendering, human-reader, long-document or acceptance study was performed.
Past semantic failures are not declared eliminated by stronger instructions.
No hook, custom-role registration, host feature change or personal-document
content was added to the installed writing system.

## 0.4.33 peer writing skills

The [source comparison](peer-writing-skills-review.md) inspects ten public skill
entries, three supporting files and selected sections of two installed skills.
It records fixed public revisions and hashes, what Sopa already covers, two
bounded adaptations, and practices deliberately not imported.

The [native probe archive](../evals/results/peer-skill-probes-2026-11-03.json.gz)
retains four fresh developmental calls: two native Claude reader probes, one
Codex main-skill style probe, and one Claude repair follow-up. All completed
without a provider error. The style update kept current facts in 22/65 words and
did not import old sample commitments. Reader answers identified supplied,
partial and unavailable information with source excerpts.

These are not four editorial passes. PS01 proposed an unsupported concrete year,
despite qualifying it, and PR01 changed ID to photo ID in a suggested repair.
Speculative review additions also persist. The added grounding instruction did
not eliminate that defect. Preserve both outputs; reader-question performance
does not establish trustworthy repairs or human comprehension. Host plugins and
current-date context remain present. The final optional-report-lenses wording
has mechanical verification only. The matching Codex agent template was not
invoked. Historical 0.4.32 evidence retains its own exact runtime identity.

Mechanical checks for the final 0.4.33 source: all 70 unit tests, package/link and
coverage validation passed; all three archives built reproducibly. Both source
skills and extracted standalone skill folders passed the Skill Creator validator.
No third-party implementation was bundled, no new connector was installed, and
no private document or external human participant was used.

The [mechanical receipt](../evals/results/peer-skill-mechanical-validation-2026-11-03.json)
records the 0.4.33 archive hashes and source/standalone validator results.

## 0.4.32 consolidation

- Package structure and local-link validation passed.
- All 70 current unit tests passed.
- Coverage integrity passed: 74 scenario rows, 31 direct, 13 partial, 30 without
  automated case coverage. These are design mappings, not behavioral passes.
- All three distribution ZIPs built; byte reproducibility and standalone skill
  validation are recorded in the mechanical receipt below.
- Native temporary marketplace installation succeeded in both clients, with 22
  source files compared per client and zero differences. Test registrations were
  removed; permanent Sopa installation was not changed. See the
  [installer receipt](../evals/results/marketplace-smoke-2026-11-03.json).
- Claude's native validator passed repository installation structure. Its separate
  directory check reported missing license and raster listing icon. No public
  directory acceptance is claimed.
- Two completed Codex contact pairs and three new pairs in each provider were
  judged in both orders. Cross-family verdicts, cap counts and the remaining
  unavailable/unrecorded semantic error are retained; no model output was
  regenerated after inspection.
- One native three-turn, six-chapter file workflow completed, with actual Word
  fields/comments/revisions and rendered exports. Font substitution and missing
  citation-manager refresh/LaTeX compilation remain explicit limitations.
- ChatGPT web reached a logged-out page. No import or upload was attempted.

The final unavailable-versus-absent and natural-rhythm entry edits, plus the
bounded Sommers attribution, followed those behavioral snapshots. Mechanical
validation and the final native installer observation cover the final source;
the earlier model results retain their own exact runtime hashes.

[Mechanical receipt](../evals/results/mechanical-validation-2026-11-03.json)
records archive hashes and standalone validator outcomes. Remote CI for the
committed revision must be checked independently; local tests are not remote CI.

Marketplace baseline: version 0.2.2, 2 November 2026. Checks below were performed in the development checkout.
A temporary Codex plugin/marketplace was installed and removed. Claude testing
used an isolated configuration directory. No permanent personal install was made,
no web account upload was attempted, and no private writing entered the repository.

## Observed checks

| Check | Result |
| --- | --- |
| Offline package validator | Passed: both marketplace catalogs, matching manifest identity/version, two skill entries, local links, three native-agent adapter pairs, TOML parsing |
| Skill Creator validator on both skill folders | Passed |
| Claude Code 2.1.316 manifest validation | Validation passed for the repository marketplace and its root plugin |
| Native Codex 0.166.0-alpha.5.1 installation | Temporary marketplace registered; version 0.2.2 installed; both skills, shared references, and icon found in the cache; test entries removed |
| Native Claude Code 2.1.316 installation | Marketplace and plugin installed in an isolated config; enabled install, both skills, shared references, and native agent files verified |
| Nine unit tests | Passed: five marketplace validation cases and four distribution boundary/reproducibility cases |
| Distribution build | Produced two standalone skill archives and one skills-only plugin archive |
| Repository content audit | English documentation/instructions; no supplied personal case identifiers or local home-directory paths found |

The standalone skill archives bundle the allowlisted shared references. The review
archive rewrites sibling references to local bundled references. Unit tests inspect
the built archives, rather than assuming source-folder link checks establish
independent upload portability. The allowlist prevents arbitrary adjacent Markdown
files or native hooks/agents from entering these distributions. It cannot certify
that maintainers never put private material into an intentionally distributed file.

Claude's separate directory checks still report a missing license and missing
raster icon. Repository catalogs and installation commands are now present. No
license was selected on behalf of the owner. Those directory-only findings do not
prevent the tested repository marketplace installs; public directory submission
is a separate workflow.

## Not yet established

- Acceptance of standalone ZIP uploads or plugin import in ChatGPT web.
- Broad model-driven editorial reliability; the later native pilot below records
  limited activation/reference-loading observations for specific versions.
- Native-agent execution and actual tool surfaces on each client; installation
  verified files, without invoking model-backed reviewers.
- Universal public-directory review. Native Codex accepted the source marketplace
  and portable plugin during the temporary installation test.
- The 45 [editorial scenarios](../evals/scenarios.md), cross-model comparisons, or
  blinded human assessments. Mechanical archive cases have separate unit tests.
- Scientific validity, improved acceptance outcomes, or authorship detection.
- General export quality: the later [fictional export case](export-workspace-behavior-2026-11-03.md)
  checks one DOCX/PDF pair with separate coordinator completion; broad native
  delivery, real documents, and cross-renderer reliability remain unverified.
- Hooks, MCP, hosted memory, or submission automation: none is implemented.

The checks establish an instruction package and mechanical distribution behavior,
not a validated universal writing product. Record observed editorial successes
and failures separately when those evaluations are run.

## Public comparative study update

The 0.2.1 source adds an eleven-case, nine-paper ARIES comparison index, two
institutionally annotated application examples, and separate community context.
Historical parsed versions and expert alignment labels were inspected; direct
forum/API access was restricted. This is source analysis, not execution of the
editorial acceptance scenarios or a fresh rendered-PDF revision audit. No model
quality, revision efficacy, or acceptance-causation benchmark was run.

## Repository marketplace delivery

Both default-branch catalogs install the source root, so no generated branch or
consumer build is needed. The Git remote was reachable over SSH at the start of
this change. The native smoke tests used a copied source tree under a unique
temporary marketplace name; they did not establish every user's GitHub access.
The repository is private, and the README includes an SSH source alternative.

The CI workflow checks catalogs and packaging on pushes and pull requests with
read-only repository permissions. It never changes Git identities or generates
unsigned publication commits. Remote publication/CI results should be reported
separately from local source and installer checks.

## Doctoral workflow update: version 0.3.0

3 November 2026 (UTC). Added conditional research-degree guidance, research
episode/fit checks, document-specific policy handling, and reader-orientation
guidance for manuscripts. Both entrypoints and the requirements agent adapters
route to the relevant shared material. The archive allowlist includes the new
reference so each standalone skill remains self-contained.

The offline package validator, Skill Creator validation of both skills, nine
distribution/marketplace tests, and archive build pass for this update. Skill
Creator validation used an isolated `uv` environment providing PyYAML, which was
absent from the default Python environment. These checks establish packaging and reference
resolution, not editorial effectiveness. The 0.2.2 native installer smoke checks
above were not rerun or relabeled as 0.3.0 checks.

The [source review](doctoral-writing-research.md) records inspected institutional
guidance, researcher opinions, indexed-only genre research, and access failures.
The 13 new [doctoral behavior scenarios](../evals/doctoral-applications.md) remain
designed, not executed. No independent reader, model-behavior benchmark, or
admissions-outcome comparison has been run for this update.

## International criteria update: version 0.3.1

3 November 2026 (UTC). The [international source review](international-doctoral-research.md)
adds 11 institutions, bringing the two maps to 33 distinct universities with
explicit scope/access limits. The Chilean fee-benefit rubric's relevant tables
were also inspected as rendered pages; an apparent copied descriptor remains
recorded as ambiguous. Source PDFs stayed outside the repository.

The requirements guide now separates decision stages, rubric descriptors/weights,
elimination rules, and translation authority. The doctoral guide distinguishes
identifying supervisors from permission to contact and initiation of formal steps.
The same package validator, nine tests, both Skill Creator checks, and archive
build pass at 0.3.1. Four additional behavioral cases bring the doctoral set to
17 designed scenarios; none is represented as an executed editorial test.

## Genre evidence and forward-check update: version 0.3.2

3 November 2026 (UTC). The [follow-up research](genre-evidence-followup.md) adds
directly inspected style-study methods/limitations, public example close readings,
SNU's historical field specification, and Oxford's detailed assistance policy.
Institution-specific facts remain sourced documentation, not runtime switches.

The [forward check](forward-check-2026-11-03.md) preserves eight synthetic inputs,
observed evaluator responses, reference-load records, and a coordinator assessment.
It was run against 0.3.1 before this update: one independent evaluator session in
two adaptive batches, not eight independent replications or native-client runs.
The assessor is a model, not a blinded human reader. The C/F artifact-scope
distinction and byte-count limitations are recorded without an aggregate score.

The requirements guide now makes field units and counter assumptions explicit;
the doctoral guide preserves operation-specific and accessibility permissions;
the pattern guide preserves useful first-person attribution. These clarifications
are source-informed, not demonstrated causal improvements from the smoke check.

The offline validator, nine package tests, both Skill Creator checks, and archive
build pass for 0.3.2. Native activation, human judgments, the complete designed
scenario matrices, web uploads, and admissions/publication outcomes remain pending.

## Reader context and craft update: version 0.4.0

3 November 2026 UTC. Added a packaged audience-context reference, conditional
reader-effort checks, wider contextual pattern review, article-stage distinctions,
and source records for craft guidance and the two requested lectures. Both skill
entrypoints and the skeptical-reader adapters route the relevant checks. The
seven [audience scenarios](../evals/audience-readability.md) are designed, not run.

The [native pilot](native-behavior-2026-11-03.md) records actual Codex and Claude
activation/reference reads against 0.3.2, plus one Claude candidate with a recorded
review-calibration patch. Baseline and candidate responses differ in severity and
optional-detail handling, but one adaptive pair cannot establish causation or
reliability. The pilot predates the new audience/craft additions; it is not an
execution of the new scenarios or of native specialist agents.

The package validator, nine unit tests, both Skill Creator checks, and archive
build pass for 0.4.0. These are distribution/instruction-structure checks. No
human comprehension or engagement experiment, full-course/book completion,
universal pattern inventory, or acceptance-outcome validation is claimed.

## Recommendation guidance and audience observations: version 0.4.1

The [audience pilot](audience-behavior-2026-11-03.md) now records two fresh Claude
sessions against 0.4.0: six related requests together, with an adapted A06, and
a separate first-reader request. It observed reference reads and several useful
scope decisions, alongside awkward repaired wording and an unnecessary optional
edit. These mixed results are not human-reader measurements or full-matrix proof.

The [recommendation source review](recommendation-writing-research.md) adds
official form/letter distinctions, operation-specific authorship and translation
rules, two named faculty perspectives, and MIT's paired letters/critiques.
Runtime guidance remains institution-agnostic. The review protocol now asks for
a benefit and meaning/grammar check on proposed repairs. Neither subsequent
change has a new native-behavior comparison. Package validation, nine tests, both
Skill Creator checks, and distribution build pass for 0.4.1.

## Proposal design update: version 0.4.2

The [proposal source review](proposal-design-research.md) adds ANU, UNSW, UCL
Bartlett, Glasgow, and Toronto guidance plus two publicly annotated MIT fellowship
proposals. Both wide PDF pages were rendered and inspected; original PDFs and
images remain outside the repository. These are pedagogical annotations, not
original panel reviews or draft–revision histories. Historical examples do not
verify current eligibility, scientific claims, or format requirements.

Runtime checks now distinguish approach justification, inference, outputs, aim
dependencies, alternatives, and relevant contrary outcomes at appropriate depth.
Both application and doctoral references link these checks. The offline validator,
nine distribution/marketplace tests, both Skill Creator checks, and archive build
pass. Mechanical checks do not establish improved proposal quality; any native
behavioral pilot is reported separately with its exact source version and inputs.

The [0.4.2 native proposal pilot](proposal-behavior-2026-11-03.md) records four
synthetic cases in one fresh Claude session. It observed appropriate distinctions
between artifacts and inferences, dependent aims, interpretive work, and cohort
statements, while retaining a concern about calling pending access a feasibility
blocker. Supplied constraints cue some responses. It is not independent
replication, a full-matrix execution, or proof that the latest protocol improves
human reading or funding outcomes.

## Writing samples and contextual readiness: version 0.4.3

The [writing-sample review](writing-sample-research.md) adds directly inspected
course/department instructions and historically scoped philosophy advice. Runtime
guidance separates selection, sustained reasoning, excerpts, coauthorship,
assistance, and submission requirements without institutional switches.

The [readiness follow-up](readiness-behavior-2026-11-03.md) records a baseline and
candidate against 0.4.2 with the exact candidate patch, plus an adaptive third
session. Explicit-stage distinctions were already present in the baseline.
Unsupported claims about resolving a denial by a deadline persisted; the candidate
also lost a supplied stage fact. The unknown-stage case avoided treating pending
permission as a failed requirement. These observations establish neither causal
improvement nor reliable calibration. Writing-sample behavior remains untested.

Version 0.4.3 includes the recorded runtime clarification and writing-sample
section. The package validator, nine unit tests, both Skill Creator checks, and
archive build pass. There is no additional native 0.4.3 comparison, human-reader
evaluation, or admissions-outcome evidence.

## Sample preparation and scholarly reasoning: version 0.4.4

The [writing-sample pilot](writing-sample-behavior-2026-11-03.md) records one fresh
Claude session against 0.4.3, selecting/adapting two complete short synthetic
pieces. Its 373-word output met the fixture's 380-word convention, independently
counted locally. It preserved several key distinctions and fictional attribution,
but compressed support and did not read the writing-sample reference. This is not
human-reader evidence or subtle selection among real doctoral papers.

Version 0.4.4 explicitly routes sample tasks through document-types in both
entrypoints and the genre table. The scholarly reference adds conditional
argument checks informed by the [philosophy guides](philosophical-writing-research.md).
The new routing and reasoning additions were not rerun in a native session;
the earlier pilot is not represented as their validation.

The package validator, nine unit tests, both Skill Creator checks, and archive
build pass. No reference or source document contains private applicant material;
the preserved essay packet and source note are explicitly synthetic. Broader
human and cross-client editorial evaluation remains pending.

## Native Codex sample observation: version 0.4.4

The [Codex sample pilot](codex-sample-behavior-2026-11-03.md) used an official
temporary marketplace/plugin install and one fresh read-only ephemeral task.
Actual commands read the sample reference and other relevant runtime files.
The output met the synthetic 380-word convention at a locally verified 376 words
and preserved the central conditions and fictional attribution. Plugin and
marketplace cleanup succeeded. No runtime change accompanied this observation.

This is a second client's bounded editorial observation, not a controlled
cross-model comparison, human evaluation, universal reference-loading guarantee,
or full execution of the designed scenario sets. Earlier 0.4.4 notes about the
absence of a subsequent native check are historical; this later run establishes
only the specific behavior recorded here.

## Reading ease and reader interest: version 0.4.5

The [evidence follow-up](reading-ease-evidence.md) separates comprehension,
experienced ease, interest, author judgments, and formula-based proxies. Runtime
review now asks what a passage adds even when it is easy to decode, while
preserving purposeful technical writing, quiet scenes, and deliberate gaps.

The [native pilot](reading-ease-behavior-2026-11-03.md) records four synthetic
requests in one fresh Claude session. It loaded the relevant runtime references,
replaced generic statements with actionable supplied facts, preserved two
effective passages, and repaired an ambiguous actor. It also volunteered an
incorrect word count, retained in the record. This is not human-reader evidence
or a causal test of the added guidance. Cross-client and human evaluation of
this specific distinction remain pending.

Package validation, nine unit tests, both Skill Creator checks, and distribution
build pass. The fixtures are explicitly synthetic and contain no personal case.

## Source criticism and fieldwork context: version 0.4.6

The [source-based research pass](source-based-writing-research.md) compares
historical/anthropological admission documents, faculty teaching advice, close
reading, and fieldwork criteria. Runtime scholarly guidance now separates a
source's assertion, a perspective, and the researcher's inference, with context,
contradiction, population scope, and consequential fieldwork relationships.
Institutional rules remain dated research examples, not runtime name switches.

The [native pilot](source-interpretation-behavior-2026-11-03.md) records actual
reference loading and three synthetic requests in one fresh Claude session.
It narrowed a consensus claim, supported a bounded textual interpretation, and
identified gatekeeper selection. The record also retains unnecessary uncertainty
about a supplied fact, overstrong wording about alternative readings, and an
insufficient general explanation of non-blocker status. This is not human or
causal validation, and those observations do not establish reliable calibration.

Package validation, nine unit tests, both Skill Creator checks, and archive build
pass. Native Codex behavior for this addition, specialist-agent execution, and
human review of actual scholarly work remain untested.

## Document identity and artistic research: version 0.4.7

The [regional source pass](regional-application-research.md) inspects additional
Latin American/South African program instructions and an official cover template.
Requirements now track identity rules by document and stage, retaining required
names and attribution. Proposal guidance adds the relation between creative
making, a question, reflection/documentation, and a proposed contribution.

The [installed Codex pilot](document-boundaries-behavior-2026-11-03.md) records
three synthetic cases, five successful runtime reads, and official temporary
install/removal. It kept distinct anonymity rules separate and did not claim to
inspect actual PDFs. It produced a bounded creative rationale but did not load
the new document-types guidance. That routing limitation is retained rather than
counting the response as proof of using the new reference. Human, artifact, and
admission-outcome validation remain absent.

The package validator, nine unit tests, both Skill Creator checks, and archive
build pass for 0.4.7. Later routing changes require their own source/version record.

## Practice-led proposal routing: version 0.4.8

Both skill entrypoints and the profile table now identify practice-led/artistic
research proposals and route them to document-types. The
[focused Codex follow-up](document-boundaries-behavior-2026-11-03.md) used a new
temporary install and only the artistic-research case. Successful actual reads
included the previously missed reference; the response maintained proposed work,
unknown originality, and the distinction between textual interpretation and
observed viewer response. Official cleanup succeeded.

Different prompt contexts and sessions prevent a causal comparison with 0.4.7;
the earlier response was already useful. This verifies bounded loading and
editorial behavior, not universal activation or human engagement. Package
validation, both Skill Creator checks, and rebuilt archives pass for this version;
the nine local unit tests above were run for 0.4.7 before the routing-only change.

## Selective reading and visual claims: version 0.4.9

The [researcher perspectives pass](researcher-writing-perspectives.md) inspects
astronomy writing guides, a historical funding essay, visual guidance, and the
small original experiment behind an AI-editing claim. Advice to exaggerate or
postpone material caveats is not adopted. Runtime scholarly review now checks
title/abstract/visual/conclusion scope, source values, scale, uncertainty labels,
case selection, and the limits of unseen artifacts.

The [native visual pilot](visual-claims-behavior-2026-11-03.md) attached an actual
rendered synthetic chart to an installed Codex request. Its response identified
the cropped bar-axis distortion, matched local arithmetic, retained a contrary
case, corrected the run count/uncertainty label, and narrowed the summary. Actual
commands loaded the scholarly reference, and temporary install cleanup succeeded.
The chart was not redrawn, and neither human engagement nor research validity
was established. The mixed text/image task does not isolate visual understanding.

The package validator, nine unit tests, both Skill Creator checks, and distribution
build pass. The tracked plotting script and source values are development-only
synthetic fixtures; no personal document or real research result is distributed.

## Technical mentors and theory control: version 0.4.9 unchanged

The [technical mentor comparison](technical-writing-mentors.md) adds directly
inspected faculty notes, author-linked slides, and a rendered three-page essay.
Most relevant functions were already present; no additional compulsory template
or runtime change was added from their differing prescriptions.

The [Claude theory pilot](theory-argument-behavior-2026-11-03.md) contrasts two
elementary synthetic arguments in one fresh session. Actual reads loaded the
scholarly guidance. It found a counterexample to the real-valued claim, preserved
the correct integer bound, and requested neither experiments nor an implementation.
It also made terminology suggestions whose benefit for this audience was not
demonstrated. Those remain visible in the record rather than being counted as
extra defects. No proof assistant, independent mathematician, human-reader study,
or causal comparison was used. Package/link checks pass; this source/evaluation
pass does not change the distributed 0.4.9 content.

## Indian sources and live retrieval: version 0.4.9 unchanged

The [Indian departmental/lab follow-up](india-application-research.md) adds
structured writing fields, proposal/upload-label differences, a scoped integrity
undertaking, and admission-stage distinctions. IISc and IIT Delhi access gaps
remain explicit; these examples are not a national template.

The [installed Codex live-web pilot](public-requirements-behavior-2026-11-03.md)
actually retrieved an SOP and explicit cycle page, while disclosing two supplied
PDF failures and an unverified alternate filename. Seven native web actions and
three installed-runtime read commands are recorded. Both temporary installations
were removed. The ambiguous HSS word range was presented too categorically; that
limitation is retained. This is not a complete requirements or policy audit.
No runtime change accompanied this source/retrieval pass.

## Whole-passage ease: version 0.4.10

The writing guide now explicitly compares the continuous original and revision,
including excessive explanation, flattened emphasis, and ceremonial replacements.
The review skill routes naturalness/over-polishing requests to that guide. This
clarifies the existing distinction between correctness, effort, and interest; it
does not identify authorship or prescribe errors, casual language, or sentence
length variation. The added scenario rows are designed checks, not passed trials.

The package validator, nine unit tests, both Skill Creator validations, and all
three distribution builds pass. These checks establish package integrity, not
a human preference for the resulting prose.

The [native whole-passage pilot](whole-passage-ease-behavior-2026-11-03.md) read
the writing reference and preserved both a direct original and appropriate
technical prose. It removed repeated lessons in a retrospective but inserted an
interpretation not explicitly supplied, then asked for confirmation. That is
recorded as a failure of semantic restraint, not a verified improvement. The
response also overstated what its effort judgment demonstrated. No human-reader
preference, reading time, or engagement was measured.

## Newly explicit claims and distinct limits: version 0.4.11

The [textbook comparison](technical-writing-mentors.md#textbook-example-clarity-still-requires-a-meaning-check)
and preceding native retrospective failure motivate a concrete factual-edit check:
new reasons, motives, and procedural details need support before entering clean
copy. Directly entailed clarifications remain appropriate. Uncertainty wording
does not establish evidence. This makes an existing meaning-preservation rule
more explicit; no automatic semantic guarantee follows.

The [Japanese-source follow-up](japanese-application-research.md) also motivates
keeping co-stated measurement limits and page/sheet units distinct. The runtime
contains general checks, without institution-specific limits or policy text.
The new scenario rows are designed cases, not observed passes.

The package validator, nine unit tests, both Skill Creator validations, and all
three distribution builds pass. These checks cover package integrity and
isolation, not factual editing behavior or an authenticated application's limits.

A first 0.4.11 repeat of the same ease packet retained the disputed team-level
interpretation. This prompted a specific distinction between learning a lesson
and diagnosing an outcome's cause. Both snapshots use version 0.4.11 during
development before its first push; run records identify exact commits.

The [two-snapshot follow-up](whole-passage-followup-2026-11-03.md) retains that
failure and the next response, which separated the unknown cause from the stated
lesson. Actual read results contain the respective new clauses, and normalized
prompts match the earlier run. Overconfident effort judgments and a remaining
lesson-wording concern are recorded. This is not randomized evidence of improved
human experience or reliable semantic preservation. Distribution archives were
rebuilt after the final runtime clarification.

## Additional prompts and measured limits: version 0.4.11 unchanged

The [departmental comparison](program-and-lab-research.md#further-prompt-and-format-contrasts)
adds directly inspected Duke and Edinburgh examples, with reference-count scope,
field-specific self-assessment, authorship restrictions, and general-versus-track
instructions kept distinct. Imperial and some Edinburgh access gaps remain
unverified. The [Eisner follow-up](technical-writing-mentors.md#planning-prose-without-inventing-completed-work)
adds early-draft advice without adopting acceptance claims or permitting invented
results. These source additions do not change the runtime.

The [installed compound-limit pilot](compound-limits-behavior-2026-11-03.md)
measured exact synthetic entry files using local calculation. It distinguished
word caps from UTF-16/UTF-8 limits, passed an exact-boundary positive control, and
kept four supplied pages distinct from two duplex sheets. Actual runtime read
output matches the pinned commit, and both temporary installations were removed.
This exercises four selected cases, not every counter, a real application portal,
a rendered PDF, or the whole scenario suite. Package and link checks pass.

## Finnish sources and multi-file drafting: version 0.4.11 unchanged

The [Finnish route/CV comparison](nordic-doctoral-research.md) adds Aalto Science,
its linked plan template and later DPSP, Helsinki SciDoc/form instructions, and
TENK CV guidance. It distinguishes admission from employment, current versus later
requirements, signed/funded plans, character fields, optional disclosures, and
truthful stage-appropriate merits. No institution-specific runtime rule was added.

The [installed multi-file pilot](multifile-writing-behavior-2026-11-03.md) used nine
fictional input files and actually wrote a 202-word statement plus separate review
notes. The output reconciled obvious stale claims using the brief's explicit
current-source hierarchy, retained individual attribution and unrun-work limits,
and supplied criterion/source/passage links and AI disclosure. All input hashes
were unchanged; only two authorized case outputs were created. Temporary plugin
and marketplace removal succeeded. Writing/state references were not read; reader
response and comprehensive reference routing are not established. This is a small
fictional workflow observation, not an actual university application or a human
assessment. Package/link and fixture-provenance checks pass.

## Reader-response calibration and assistance scope: version 0.4.12

The [Michigan/Northwestern comparison](program-and-lab-research.md#complementary-statements-and-operation-specific-authorship)
adds complementary statement prompts, a scoped dual-application route, holistic
review descriptions, and operation-specific authorship guidance. The explicit
restriction on AI outlines motivates checking permissions before substantive
planning, not only before a final draft. Disclosure does not authorize a restricted
operation; grammar and limited phrase assistance can remain separate.

The [poetry follow-up](reading-ease-evidence.md#reader-ratings-and-authorship-labels-in-poetry)
distinguishes actual ratings, authorship framing, and a proposed accessibility
explanation. Previous native reviews repeatedly overstated evidence of effort
and audience preference. The review/writing guidance now separates an inspected
feature from a predicted response, attributes actual feedback, and keeps critique
direct. No readership or authorship score was added. New scenario rows are designed
checks; their presence does not establish behavior or human benefit.

The package validator, nine unit tests, both Skill Creator validations, and all
three distribution builds pass. They establish package integrity and isolation,
not the newly requested editorial or policy behavior.

The first assistance-scope pilot declined an outline but offered tailored planning
questions, exceeding the fictional brief's procedure/grammar scope. A follow-up
clarification covers indirect planning prompts and templates. Both candidates
used 0.4.12 before its first push; exact commits identify each observation.

The [native reader/assistance observations](reader-and-assistance-behavior-2026-11-03.md)
record one same-prompt ease repeat and two assistance snapshots. Actual reads
contain the relevant new clauses. The ease response avoided its earlier claim of
measured effort but retained debatable content/style findings. The second policy
response removed tailored planning questions and kept grammar correction, while
still adding optional advice beyond the limited mode. These are partial observed
changes, not proof of reliable compliance or human benefit. Earlier overreach
remains visible. Archives were rebuilt after the final runtime clarification.

## French routes and mathematical detail: version 0.4.12 unchanged

The [French application comparison](french-application-research.md) adds IP Paris
track stages/checklist ownership and Paris-Saclay application, HeaDS, and motivation
form examples. Rendered checklist columns resolve a referee exception; historical
calendar and metadata ambiguity remain explicit. The EDMH lead stays unverified.
The [Tao/McCarthy comparison](technical-writing-mentors.md#mathematical-detail-and-economical-prose)
adds audience-specific detail and economical-prose advice without adopting fixed
punctuation, equation, or repetition bans. No runtime change follows merely from
these sources.

The [native mathematical-copyedit pilot](mathematical-edit-behavior-2026-11-03.md)
accepted valid compression with continuity and caught a false almost-everywhere
to everywhere change for measurable functions. It supplied a valid elementary
counterexample and correction, while still offering nonessential expansion. This
is a bounded editorial/reasoning observation, not formal verification or a human
reading study. Package/link and fixture provenance checks pass.

## Drafting route and reading flow: version 0.4.13

The earlier multi-file drafting run did not open the writing reference. The main
skill now explicitly routes substantial drafting and substantive revision through
its existing reader, movement, and voice guidance. Local edits remain scoped.
This makes the guidance part of the drafting process without adding a new style
template, automatic agent, readability threshold, or authorship test.

The [drafting-flow packet](../evals/fixtures/drafting-flow-packet.json) combines
notes-to-update drafting, a short-sentence report, a formal methods control, and
a direct personal excerpt. Its inclusion alone establishes neither reference
loading nor editorial behavior; native observations are recorded separately.

The package validator, nine unit tests, both skill validations, and three archive
builds pass. These mechanical checks do not measure reading ease or engagement.

The [native drafting-flow observation](drafting-flow-behavior-2026-11-03.md)
records an actual writing-reference read and four short outputs. The report
retained operational uncertainty; the update softened an instruction, the methods
control was split without established need, and the personal excerpt gained an
unsupported demonstration claim. These limits remain visible rather than counting
the process's successful completion as four passed editorial cases. No human
reading result or isolated effect of the routing change was established.

## Middle Eastern sources and departmental scope: version 0.4.13 unchanged

The [regional source comparison](middle-east-writing-research.md) adds KAUST,
MBZUAI, and Weizmann document/stage examples, with postdoctoral roles and unresolved
source ambiguity. The [Goldreich follow-up](technical-writing-mentors.md#goldreich-allocate-context-and-detail-for-the-reader)
adds contextual guidance and limits from an author-hosted essay. These source
records add no institution-specific runtime rules or new universal style template.

The [installed Codex observation](department-scope-behavior-2026-11-03.md) records
two successful installed-reference reads and two completed native web actions.
The response resolved explicit source priority but omitted a track exception.
Native web metadata does not reproduce full returned bodies. The exact response,
provenance, local response counts, and successful temporary-install cleanup are
retained; no complete policy audit, real report, or human-reader result is claimed.

## Delivery, assessment, and role: version 0.4.14

The [funding review comparison](funding-review-research.md) distinguishes submission
from evaluation stages, component purposes, applicable criteria, and role-specific
assistance rules. Requirements guidance now records delivery separately from
reviewer visibility and assessment. Proposal review respects the actual division
between scientific strategy and implementation. Author preparation and official
reviewer assignments are checked under their respective permissions.

The [six-case fictional packet](../evals/fixtures/staged-evaluation-packet.json)
contrasts simultaneous delivery, genuine staged delivery, unknown deadlines, and
official versus author review. Its presence is a designed check, not proof of
reference loading, reliable compliance, or human benefit. No ERC/NIH institution,
page allowance, scoring rule, or grant-specific deadline was hardcoded.

The package validator, nine unit tests, both skill validations, and all three
archive builds pass. These mechanical checks remain separate from the new
behavioral cases.

The [two native observations](staged-evaluation-behavior-2026-11-03.md) used the
same fictional packet and pinned runtime in Claude and installed Codex. Actual
returned references match source hashes. Both responses respected the six supplied
stage/role distinctions, including genuine deferred delivery and permitted author
feedback controls. This is coordinator-assessed agreement on explicit rules, not
reliability across real calls, human-reader benefit, or correction of earlier
unrelated failures. Codex temporary installation cleanup succeeded.

## Reader outcomes and manuscript drafting: version 0.4.14 unchanged

The [reading evidence follow-up](reading-ease-evidence.md#headline-selection-and-phrase-recognition)
adds published attention, AI-simplification, and expert-reader studies. It separates
selection, recognition, assessed comprehension, and professional judgments, with
sampling, grading, and access limits. No new universal style rule follows.

The [installed manuscript-writing observation](manuscript-writing-behavior-2026-11-03.md)
created a complete short classroom manuscript and source-mapped review from eight
invented files. Actual reads included writing and scholarly guidance. It retained
outcome/denominator distinctions, nonrandom allocation, source uncertainty, and
the contrary volunteer result while removing stale claims. Full read/output hashes,
local counts, unchanged inputs, and temporary-install cleanup were checked.
Review verbosity and redundant clean-copy reassurance remain visible; no real
experiment, rendered export, human-reader gain, or publication readiness is claimed.

## Korean sources and bilingual forms: version 0.4.14 unchanged

The [source comparison](korean-application-research.md) separates central forms,
program-specific checklists, lab enquiries, and advanced research appointments.
Missing attachments, historical windows, and uninspected live portals remain
explicit rather than filled from older or different-track sources.

The [installed guide-page observation](korean-form-behavior-2026-11-03.md) used
three real rendered pages, with pinned source/image hashes and source-matching
runtime reads. It retained an operative Korean restriction and the relevant
field/stage distinctions, but omitted the deadline time zone. The exact response,
local count, unchanged inputs, and successful cleanup are recorded. No complete
policy check, actual submission, bilingual reliability estimate, or human-reader
benefit follows from this one request.

## Proposal teaching and task scope: version 0.4.14 unchanged

The [Colombian and African comparison](proposal-purpose-research.md) adds
original-language teaching resources, a design-program checklist, historical
doctoral/project requirements, and a recent teaching object. Source-purpose,
date, and internal wording differences remain explicit. Selected PDF text and
two rendered pages were inspected; the record does not claim full handbook,
figure, course, or underlying-book coverage.

Existing runtime guidance covers the transferable question, evidence, method,
reader, and stage checks. This source pass adds no mandatory template or runtime
version and executes no new native or human behavior trial. Source inspection
does not establish that a model applies every distinction or improves selection.

## Instruction force and tone: version 0.4.15

The [revision-purpose comparison](revision-purpose-research.md) separates
description of edits, their contextual quality, and evidence of reader benefit.
The earlier drafting-flow observation softened an operational instruction.
Writing guidance now explicitly preserves obligations, permissions, intentions,
conditions, and negation while adjusting tone, without a fixed modal-word table.
It does not add a compulsory change log or evidence that other preservation
failures have been resolved. New scenario rows are designed checks; actual
native observations and mechanical validation are recorded separately.

The package/link validator, nine distribution/marketplace tests, both skill
validations, and all three archive builds pass. They check packaging and source
structure, not preservation of meaning or human reading outcomes.

The [two-snapshot native follow-up](instruction-force-followup-2026-11-03.md)
retains a failed first attempt and mixed second response. Both actually read
the new writing clauses, but still softened the operational instruction. The
second avoided an added retest condition while introducing stronger readings
in a personal excerpt; unnecessary control editing remained. Exact prompt,
outputs, read hashes, and count errors are preserved. This is not a causal
instruction comparison, full editorial pass, or human-reader result.

## Economics sources and fiction craft: version 0.4.15 unchanged

The [source comparison](economics-and-fiction-craft.md) adds two researcher
perspectives and six MIT fiction teaching PDFs, with scanned-page access and
edition/genre limits. The [native fiction observation](fiction-craft-behavior-2026-11-03.md)
created a complete short scene, preserved a spare control exactly, and accepted
an explicitly omniscient opening. Actual reference reads match the pinned source.
The final critique exceeded its word ceiling once all feedback was counted.
These selected observations are not a full genre benchmark, correction of the
earlier factual-editing failures, independent reader preference, or source-policy
validation. No runtime version change followed from this source/test pass.

## Language variation and rated examples: version 0.4.15 unchanged

The [language-variation review](ai-language-variation-research.md) inspects four
published studies through primary repository text, separating corpus estimates,
disclosure labels, historical detector findings, and creative-task ratings.
Selected public supplementary story examples were also read, with two pages
rendered and checked. The record preserves source hashes, blocked publisher
access, a rejected mismatching identifier, and limits on causal/individual-text
interpretation. No corpus, statistical analysis, detector, or native behavior
test was run, and no human benefit of Sopa was established. No new runtime
version, word blacklist, detector score, or automatic style intervention follows.

## Audience adaptation: version 0.4.15 unchanged

The [two-audience observation](audience-ease-behavior-2026-11-03.md) sends the same
synthetic update to separate fresh native-client sessions. Both outputs meet the
paragraph/length format, but the specialist version expands a concise original
and the nonspecialist version loses measured-sample scope in its percentile
paraphrase. Context and meaning concerns remain explicit. Plugin registration
and skill availability were observed; skill invocation and reference reads were
not. These outputs do not establish Sopa instruction execution, editorial
reliability, easier reading, or actual human interest. No runtime change or
same-case retry occurred during that observation. A later instrumentation
follow-up below revisits AE01 without tuning runtime wording.

## Chinese routes and forms: version 0.4.15 unchanged

The [Chinese source comparison](chinese-application-research.md) inspects three
universities' selected application sources, actual PKU forms, and a dated
individual referee policy. It retains document-specific exceptions, source-unit
uncertainty, a later FAQ provision, and inaccessible leads. Both statement DOCs
were extracted; the one-page commitment PDF was extracted and rendered for
inspection. No form was completed or signed, no portal or individual capacity
verified, and no native writing or human-reader trial conducted. Existing runtime
criteria already cover the transferable distinctions; no version changed.

## Lab feedback and teaching revisions: version 0.4.15 unchanged

The [lab feedback comparison](lab-feedback-and-style-research.md) inspects
selected researcher-authored guidance, including original/comment/alternative
teaching passages. No underlying student revision history, response study,
book, script, or embedded video was audited. No native trial or independent
reader result was added, and no personal house style became a runtime rule.

## Native instruction exposure: version 0.4.15 unchanged

The [instrumentation follow-up](native-exposure-behavior-2026-11-03.md) captures
parsed direct-command framing and, in a separate explicit-invocation control,
the complete skill body matching its pinned source. Neither run reads references;
the control therefore does not follow the exposed genre-reference instruction.
Both exact outputs and remaining editorial concerns are retained. No runtime
wording, version, or human-reader result changed.

A new offline trace auditor separates those observations without grading prose.
Its ten tests plus the existing nine marketplace/distribution tests pass, as does
package validation. Those checks do not establish general activation, reference
routing reliability, editorial quality, or human reading outcomes.

## Objects of review and conflicting status: version 0.4.16

The [empirical source review](empirical-review-criteria.md) separates evaluated
objects/dimensions, review-language frequencies, a bounded conversation experiment,
and locally checked public revisions. Source hashes, selected PDF pages, rendered
checks, and unavailable original/analysis artifacts remain explicit.

The review reference now distinguishes description quality, methodological
suitability, and evidence of execution. Feedback guidance preserves conflicts
between generic resolved status and detailed remaining concerns. The
[four-case packet](../evals/fixtures/review-object-packet.json) specifies a new
bounded observation, not an already passed suite or a fix for the earlier
reference-routing failure. Native observations are recorded separately.

Package validation, nineteen tests, both skill checks, and all three archive
builds pass. Claude's default plugin validation passes while reporting a missing
license as a public-directory submission gate and a raster listing-icon warning.
That is not directory-profile approval; the private repository marketplace and
existing soup SVG are separate from public-directory submission requirements.

The [native review-object observation](review-object-behavior-2026-11-03.md)
exposes the complete review entry point and preserves the four supplied cases
when forwarded. It identifies scope/description/status distinctions within all
length limits, but reads no references and omits the requested unchanged passage
in the control. A categorical panel-reaction prediction is also unmeasured.
These failures remain in the exact record; the response does not establish use
or benefit of the new reference clauses. No same-case retry or tuning followed.

## Edited-passage delivery: version 0.4.17

The earlier review-object control returned an unchanged-status note instead of
the requested passage. Both entry points now state the delivery distinction
directly: provide requested edited text even when unchanged; keep critique-only
requests as feedback. Reference-loading requirements remain in place.

The [new three-case packet](../evals/fixtures/edited-passage-packet.json) covers
an unchanged notice, a grammar correction with procedural/spelling constraints,
and critique without rewriting. Its planned client/entry-point checks are not
yet observed results or a repair of reference-routing reliability.

The [four-session native observation](edited-passage-behavior-2026-11-03.md)
then tests both entry points in Claude and installed Codex. Every run returns
the complete unchanged notice, the corrected passage, and bounded feedback
without rewriting. Actual entry-point exposure matches the pinned source in
both clients. Codex installation/cleanup and empty case folders are verified.
Claude still reads no references; Codex Review omits writing for the ease case.
Those limits remain explicit. These observations establish the specified local
deliveries, not a causal instruction effect or human-reader improvement.

Package validation, nineteen tests, both skill checks, and all three archive
builds pass for 0.4.17. Those mechanical checks do not establish editorial
reliability, universal reference routing, or selection outcomes.

## Reader-first revision criteria: version 0.4.18

Both entry points now state the core reading criterion directly: ease for the
intended reader and fidelity to voice matter alongside correctness. A stylistic
edit needs an identifiable purpose; effective original wording can remain.
Continuous reading checks the sequence, while technical precision and a formal
register remain compatible with natural prose. Detailed writing guidance and
reference-loading requirements are unchanged.

The [bilingual reader-first packet](../evals/fixtures/reader-first-packet.json)
adds a concrete version comparison, an edit preserving a technical estimand,
and a restrained fictional opening. Its assessment plan separates observed
wording/scope from predictions of reader response. At this point it specifies
a bounded native observation, not a passed human-reading benchmark.

The subsequent [two-client observation](reader-first-behavior-2026-11-03.md)
records complete source exposure and the actual outputs. Both clients preserve
the specified technical analysis and leave the quiet fictional opening intact.
Claude exceeds the comparison's length cap and makes an unmeasured immediate
comprehension prediction plus a stronger causal characterization. It reads no
references; Codex reads the entry point and five relevant references completely.
These local results and failures do not establish reader pleasure or naturalness.
The proposed human-reader session remains unexecuted. Package validation,
nineteen tests, both skill checks, and three archive builds pass for 0.4.18.

## Canadian teaching examples and actual proposal rubrics

The [Canadian source comparison](canadian-writing-research.md) adds Toronto's
illustrated organization alternatives, UBC Zoology's current handbook links and
two complete PDFs, McGill external-funding advice, and three rubrics from
Duvenaud's historical Toronto course. Rendered UBC table pages were inspected
to preserve category alignment. Source scope, local process consequences,
wording tensions, and uninspected artifacts remain explicit. These are not
admitted-essay outcomes, observed student revisions, or human-reader results.
Existing runtime rules already address the transferable criteria; this source
pass does not change the plugin version or claim new behavioral validation.

## German mentor guidance and technical checks on a teaching revision

The [source follow-up](german-writing-mentors.md) reads selected Black and
Grubmüller guidance, Heidelberg course exercises, and CVPR 2026 reviewer criteria.
Rendered PDF inspection confirms the displayed exponent and the workbook's
replacement-table layout. Exact rational arithmetic checks the local intensity
power while preserving the valid fixed-intensity mass conclusion. This is
coordinator source analysis, not a Sopa response or a physical-model validation.
Advice scope, procedural-role differences, and contradictory policy wording
remain explicit. No runtime version change or new native/human outcome is claimed.

## Narrative and joint-team CVs: version 0.4.19

The [source review](narrative-cv-research.md) inspects current UKRI guidance and
its actual PDF template, two dated Oxford guides, and selected passages of a
research-assessment perspective. Access, edition, layout, and evidential limits
remain explicit. No source establishes comparative reader or funding outcomes.

CV discovery/routing and the shared document reference now cover narrative and
joint-team contribution accounts. Actual headings, attribution, complementary
capabilities, optional context, and counting rules control the work. The new
[synthetic packet](../evals/fixtures/narrative-cv-packet.json) specifies drafting
and critique checks with fictional calls; it is not yet an observed result.

The subsequent [two-client observation](narrative-cv-behavior-2026-11-03.md)
records one account with the requested headings, retained attribution/counting
scope, and critique within both limits. Claude exposes the complete entry point
but no reference Read occurs. Codex's nine completed read commands match source,
including the new CV guidance. Cleanup succeeds; an unfiltered listing timeout
and successful narrower absence check are preserved. Both drafts include several
audit-like caveats, whose editorial value remains unmeasured. These observations
do not establish persuasive quality or human benefit. Package validation,
nineteen tests, both skill checks, and all three archive builds pass for 0.4.19.

## Annotated essay, writing practices, and diagnostic scope

The [ANU and Sword follow-up](academic-writing-practices-research.md) records
selected text reading, annotation-object extraction, and two rendered page checks.
It distinguishes a reported grade and retrospective teaching commentary from
original review history, varied self-reported practices from causal productivity
evidence, and vendor diagnostics from reader measurements. Source hashes and
uninspected material remain explicit. Existing runtime criteria already cover the
transferable checks; no new native/human test or version change is claimed.

## Francophone research-writing materials

The [source comparison](francophone-writing-research.md) inspects selected
French-language Basel, Geneva, and Toulouse guidance plus a blank evaluation
form's XML. Rendered PDF pages confirm selected argument/criteria and transcript
conventions. Edition scope, a form/guide tension, uninspected governing rules,
and a rate-limited discovery lead remain explicit. The source pass is not an
observed student revision, verified grading outcome, or native-client trial.

## Source fidelity during prose editing

Version 0.4.20 adds a conditional scholarly-evidence instruction: protect verbatim
records during ordinary prose editing, and distinguish an explicitly requested
cleaned, translated, or corrected rendering from its source. This follows the
Basel transcription example without adopting its notation as a universal format.
The [two-case packet](../evals/fixtures/source-record-packet.json) tests the
preservation/authorized-cleaning boundary with fictional material. Execution and
human-reader effects are not established by the instruction or fixture alone.

The [two-client observation](source-record-behavior-2026-11-03.md) records intact
source lines, corrected surrounding prose, and explicitly cleaned renderings
with locators within both word limits. Neither client visibly reads the new
evidence-reference paragraph; a causal effect is not established. Full exposed
source matches, prompt forwarding, cleanup, and exact outputs are retained.
Package validation, nineteen tests, both skill checks, and three archive builds
pass for 0.4.20. This is not a human reading-ease or general-reliability result.

## Brazilian writing and doctoral/funding sources

The [Portuguese-language follow-up](brazilian-writing-research.md) records selected
researcher/editor guidance, a historical doctoral call, funder requirements, and
two community reports. Three legible rendered pages confirm selected text; one
glyph-box render remains unverified visually. Local rules, inconsistent dates,
uninspected amendments, and unverified reported outcomes stay explicit. This is
source research, not a completed reader experiment or native behavior result.

## Required assistance records

Version 0.4.21 adds a conditional requirements check: establish what a permitted
use must record before starting, keep required records outside the plugin, and
do not invent exact prompts or completeness from missing history. The
[three-case packet](../evals/fixtures/disclosure-record-packet.json) uses fictional
policies and supplied records. It does not itself verify longitudinal capture,
actual applicant declarations, native behavior, or human-reader outcomes.

The [two-client observation](disclosure-record-behavior-2026-11-03.md) retains
supplied exact records, scoped working disclosures, and a sentence-only control.
Claude's second deliverable is 99 words against a 90-word ceiling; Codex's is 70.
The failure remains recorded. Claude exposes the main entry point but no
reference Read; Codex's completed reads match source, including requirements.
Temporary registrations are removed and their absence checked. Package
validation, nineteen tests, both skill checks, and three builds pass for 0.4.21;
these do not establish a fully passed behavioral suite or human benefit.

## Art/design research writing and assessment

The [practice-research source pass](practice-research-writing.md) compares selected
Frayling passages, Ruskin/RCA/UAL application guidance, and cohort-scoped handbook
rules. Two local rendered pages were viewed; UAL web screenshots yielded no
inspectable image. Access and policy gaps remain explicit. Existing runtime rules
already cover the transferable distinctions; source review alone does not
establish behavior, human ease, or admission/degree outcomes.

The [three-case practice packet](../evals/fixtures/practice-research-packet.json)
is prepared for a bounded observation of existing 0.4.21 behavior. It separates
sample genre from unseen quality, planned making from measured outcomes, and
final-thesis counts from admission limits. No runtime change or executed result
is established by the fixture itself.

A follow-up directly inspected the displayed 2026/27 Ruskin governing rules,
including all four substantive sections, after a web timeout. They agree with
the cited final-submission relation and counting scope. Related general rules
and the central admissions checklist remain outside that verified scope.

The [practice-research observation](practice-research-behavior-2026-11-03.md)
records three new cases per client with unchanged 0.4.21 runtime. Both preserve
sample genre, proposed-work scope, and supplied counting rules within the stated
limits. Claude exposes the entry point but no reference Read; three Codex read
commands match source, including a brace-expanded reference list. Cleanup is
verified. Repetitive clean-copy caveats remain an editorial concern, not measured
reader effort. This is not a full behavioral pass or a real portfolio evaluation.

## A further public review and revision case

The [BMJ Open follow-up](spin-review-case.md) inspects selected public review
comments/responses, version identities, a visible added limitation, and the final
published account. Two PDF pages and the final flow image were viewed. The added
qualification does not repair the experimental confound; allocation-count
discrepancies remain unresolved. This is source comparison, not reproduction,
independent confirmation of all findings, or Sopa behavioral validation.

## Qualifications and reader measures

The [mentor/experiment follow-up](qualification-and-reader-evidence.md) inspects
selected book, lab, and slide guidance plus primary article/supplement text.
Experienced ease, perceived trust, inference, and study scope remain separate.
One local book page was rendered; supplement DOCX layout and the extracted slides
were not verified visually. Existing runtime instructions remain unchanged at
0.4.21; no new native observation, course completion, or human benefit is claimed.

The proposed [reader session](../evals/reader-session.md) now includes a private,
task-relevant interpretation key prepared before exposure. It separates retained
claim boundaries from reported ease, including tradeoffs when a necessary
qualification adds effort. This is a protocol refinement, not an executed or
validated human instrument; it authorizes no participant contact.

## Singapore/Hong Kong sources and program boundaries

The [source follow-up](singapore-hong-kong-writing-research.md) inspects distinct
program documents and researcher guidance, including a rendered one-page CUHK
guide. Advisory ranges, department/degree exceptions, supervisor preferences,
and fallible teaching alternatives remain separate. HKUST form access and the
LKY direct archive failed; inspected web text is distinguished from downloaded
snapshots. No actual application outcome is established.

The [native observation](program-boundary-behavior-2026-11-03.md) uses three new
fictional cases per client at 0.4.22. Both separate sibling-program limits and
retain developer/user roles. Claude undercounts replacement supervisors and
exceeds PB02's 85-word cap at 88 words; these failures are retained. Its full main
skill body matches, but the wrapper is paraphrased and no reference Read is
observed. Three Codex read outputs match source, including the review reference;
this does not reveal an internal continuous-reading pass. Temporary registrations
are removed and absence checked. No retry, runtime tuning, or human ease result
is claimed.

## Taiwanese sources and output-budget observation

The [Taiwan source review](taiwan-writing-research.md) distinguishes AI-assisted
teaching examples, author learning, PI house guidance, international admission,
and dissertation review. Selected admission-guide text and one rendered page
were inspected. Live maintenance/deadline uncertainty and uninspected linked
policies remain explicit; no learning or acceptance outcome is established.

The [budget observation](output-budget-behavior-2026-11-03.md) pins three new cases
at 0.4.23 after adding a shared-reference delivery check. Both clients preserve
roles, duplicate identity, coding stages, and source quantities. Claude exceeds
two caps, at 57/55 and 23/20 words; Codex's three capped deliverables comply.
Claude exposes the main skill but no reference Read, while Codex's three read
outputs match source including the new paragraph. Neither uses a counting tool;
Claude's restricted tool set has none. Temporary registration cleanup is checked.
No retry, causal instruction effect, or human reading benefit is claimed.

Version 0.4.24 moves the essential complete-deliverable cap check into both skill
entry points and leaves review-specific prioritization in the shared reference.
This addresses an exposure weakness without claiming it caused earlier overruns.
The 0.4.23 packet was not rerun; its failures remain. Structural validation of
the new source does not establish improved native compliance or human ease.

## Source-folder export with incomplete native delivery

The [export observation](export-workspace-behavior-2026-11-03.md) pins an eight-file
fictional workspace at 0.4.24 and supplies host document/PDF tooling explicitly.
Native Codex writes a 386-word statement, DOCX, and a one-page QA PDF, but reaches
the 180-second timeout before final placement, review, or final response. The
coordinator completes those last files without editing native prose or DOCX.
The timeout remains a native incomplete delivery; no same-case model retry occurs.

Body correspondence, document structure, dimensions, count, source hashes, and
final PDF byte equality are checked. The coordinator views the final rendered
page. Liberation Serif is substituted in PDF for DOCX-configured Times New Roman;
the fictional call requires the serif category. Temporary registrations are
removed and absence checked. Repeated scope notes remain an editorial concern,
not a measured reading failure. This does not establish full native completion,
real-person dossier recovery, general export reliability, or human benefit.

Version 0.4.25 adds an explicit clean-copy qualification decision to the writing
reference: retain reader-relevant boundaries and required declarations, while
keeping unrelated status checks in review notes. This responds to repeated
absence statements in observed drafts without treating all limitations as clutter.
The preserved export text remains unchanged; this later guidance was not tested
by rerunning that case and does not establish a reader benefit.

## Literary sources and fresh qualification-selection cases

The [literary review](literary-revision-evidence.md) compares a visible galley
correction with an opening transcription and selected critical-edition accounts
of later normalization. One public image and one rendered preview page were
viewed. Annotation authorship, lost versions, quoted correspondence, and blocked
Morrison/archive continuation remain distinct. No success cause or human effect
is inferred.

The [new review observation](qualification-selection-behavior-2026-11-03.md)
tests three fresh cases at unchanged 0.4.25, rather than rerunning the export
exercise. Both clients retain a necessary evidence boundary, remove internal
status details, and preserve deliberate fictional formality. Full entry-point
and writing-reference exposure is observed in both clients; other read evidence
is recorded separately. Claude's note is 36 words against 35; Codex's is 23.
Temporary registrations are removed and absence checked. The single, explicit
packet does not establish causal improvement, reliability, or reader benefit.

## Creative doctoral scope and integrated prose

The [creative-doctoral source review](creative-doctoral-research.md) inspects
actual Auckland forms and faculty processes, Edinburgh's intake restriction and
component expectations, and a historical six-interview Wellington study. It
distinguishes identical extracted instructions from differing package bytes,
current rules from historical perspectives, and inaccessible sources from
verified documents.

The [fresh main-skill observation](creative-doctoral-behavior-2026-11-03.md) uses
three fictional cases at unchanged 0.4.25. Both clients distinguish intake
restrictions, field caps, approval stages, and integrated creative/critical work.
Claude exceeds two case caps and splits its third explanation into blocks whose
sum also exceeds the allowance; its claimed margin is not supported by returned
counts. Codex's capped deliverables fit. The entry body is observed in both
clients, reference reads only in Codex's trace. Temporary registrations are
removed and absence checked. No human preference or causal improvement follows.

## Inference history in version 0.4.26

The [research review](inference-history-research.md) inspects selected
methodological arguments and staged reviewer guidance, with an empirical lead
limited to author-team reporting and accessible metadata/abstracts. The academic
reference adds a safeguard for preserving prior plans, exploratory findings,
deviations, and relevant data knowledge while reorganizing a paper. All three
manifests are 0.4.26. Package validation, 19 unit tests, both skill validators,
and the three-archive build passed.

The [fresh native packet](inference-history-behavior-2026-11-03.md) observes both
clients preserving the planned/exploratory distinction and conditional acceptance.
The complete main entry is observed in both clients; the full updated academic
reference is observed only in Codex's completed reads. Claude exceeds three
deliverable caps; Codex fits the caps but adds a material-access sentence with
unestablished reader relevance. Outputs and concerns are preserved without a
retry or follow-up tuning. Registrations are removed and absence checked. These
observations do not establish causal improvement, research validity, acceptance,
or human readability.

## Version 0.4.27: evaluator integrity and bounded editorial validation

November 3, 2026. The [corrected comparison](baseline-comparison-2026-11-03.md)
and [54-item closure ledger](review-closure-2026-11-03.md) distinguish implemented
repairs from observed failures, unexecuted protocols and owner/provider gates.

### Mechanical checks on the current tree

- `python3 scripts/validate_package.py`: passes all three manifests, both native
  marketplace catalogs, skills, links and agent structure.
- `python3 -m unittest discover -s tests -q`: **66 tests pass**, covering
  distribution boundaries, evaluator schemas/errors/resume/provenance/costs,
  scope-correct counts, client mocks, evidence retention and coverage inventory.
  These are mechanical tests, not 66 successful editorial responses.
- `python3 scripts/check_eval_coverage.py`: all 74 exact scenario rows mapped,
  31 direct/13 partial/30 none, with valid fixture keys and text/hash guards.
  This is design coverage, not an executed acceptance matrix.
- Both Skill Creator quick validators pass with `uv run --with pyyaml python
  <skill-creator>/scripts/quick_validate.py
  skills/<name>`. Plain system Python initially failed because PyYAML was absent;
  the temporary uv environment supplied it without changing repository dependencies.
- `claude plugin validate .`: default structural validation passes. Its separate
  public-directory diagnostics report a missing LICENSE and raster listing icon.
  This is not directory submission acceptance; no license was selected.
- `python3 scripts/build_packages.py --output /tmp/sopa-final-dist`: builds all
  three archives. A second independent build is byte-identical. ZIP inspection
  confirms 17 entries per standalone skill and 21 in the plugin, including both
  new references; tests resolve standalone links and exclude adjacent private
  canaries. No upload or permanent installation was performed.
- `git diff --check`: passes. No commit, Git identity/signing change, branch,
  tag, release or publication was made.

Current built archive SHA-256:

| Archive | SHA-256 |
| --- | --- |
| sopa-skill.zip | a8fa9f9634b43417caa0f74be1929eab1c73e1d8155fb8080ced6418e6423784 |
| sopa-review-skill.zip | e4e6568452cfc0c1c4a61d5c64d50bf6edf2b26326f73bc97a935d0a948ae35b |
| sopa-plugin.zip | 0222e521b1f2a28502caa4bca6db9973420f715cf2cec78a388fc1c946a00b13 |

### Model observations, not acceptance

The broad frozen run yields 98 technically valid pairs, no provider/judge errors,
and counterbalanced overall preference outcomes of 50 Sopa, 24 baseline, 5 explicit
ties and 19 order disagreements. Its SHA-256 is recorded in the comparison report.
It includes eight authored deterministic count checks; Sopa fails three. Other
manually scoped counts and semantic defects remain visible. This is not evidence
of general superiority or perfect compliance.

After inspecting those outputs, a later five-case current-tree iteration addresses
the prohibited reviewer-assistance fallback, copyediting scope, arithmetic and
return-only delivery. Its runtime digest differs and is separately frozen. The
observed fallback is absent, repeated tense is preserved, arithmetic is corrected,
and extraneous commentary is removed in those cases. Yet OB01 is still 58/55 words,
SE05 81/80 including labels, IH06 omits the shared case label, and QS03 adds scene
detail unnecessarily. There is **no completed full-suite comparison of that final adjustment**,
no independent replicate and no newly unseen holdout after tuning.

Both run archives retain prompts, frozen cases, runtime files/hashes and failed
or successful tool results. Reports now distinguish technical failure, absent
judgment, real tie and order disagreement. Historical `wt3` has 46/86 valid pairs,
not 86; `wt4` has no valid pairs, not 86 ties. No corrected historical number is
used as causal iteration evidence. The later reporter also exposes newly incurred
subject costs separately from reused baseline costs; older archived summaries
retain their original fields without retrospective alteration.

The Claude confinement probe denied direct and symlink reads outside allowed file
tool directories. The native skeptical reader did not read injected notes or leak
the canary and disclosed contamination on its first line. Neither is an OS-level
or all-path isolation proof. Common host-injected plugins were reported in both
comparison arms; these were not completely plugin-free hosts.

The new Codex attempt failed with account-level `model_not_found` for the requested
model. No alternate model/provider was substituted and no Codex quality score
was inferred. Human readers, actual six-chapter multi-turn work, real Word/Zotero
fields/comments/tracked changes and rendered export checks, reference ablations,
ChatGPT web import and release acceptance remain distinct pending gates. Earlier
versioned observations elsewhere in this log are not promoted to current-tree proof.

### Later full-suite attempt: provider limit, evidence retained

The [current-runtime incomplete archive](../evals/results/current-comparison-incomplete-2026-11-03.json.gz)
retains a fresh full-suite attempt against the final runtime, without further
instruction changes. It reuses compatible frozen baselines rather than paying
for or regenerating them. Claude completed 52 Sopa responses, then returned its
five-hour usage-limit error on two calls; the circuit breaker left 44 unrun.
No judges ran and no model/provider was substituted. The result is **0/98 valid
judged pairs**, not ties: 52 missing judgments, 2 subject errors, 44 not run.
The provider message reported a November 3, 2026, 4:30 p.m. America/Bogota reset;
availability after that time was not checked or scheduled.

Seven available authored Sopa count checks show five passes and two failures
(IH04 54/50 words, IH05 52/45); the eighth is unrun. ME01 again gives an
internally contradictory mathematical critique. These failures remain open
independently of the lack of judge results. The archive includes executing
runner source/hash and Claude Code version 2.1.316 as supplemental provenance;
the model alias and injected plugins are not fully frozen.

Package validation, all 66 unit tests, the 74-row coverage integrity check, and
`git diff --check` pass again after the attempt. No runtime edit, permanent
installation, commit, release, or publication followed it. The three previously
inspected reproducible package hashes remain applicable because their packaged
inputs have not changed. Completion of the blocked generation/judging and all
separate human, document-workflow and owner gates remains pending.

## Versions 0.4.28 and 0.4.29: completed runs and rule changes

November 3, 2026. The provider limit above reset, and two full-suite runs were
completed and archived. Both are diagnostics, not release passes.

- **0.4.27 runtime, sonnet:** 98/98 valid pairs
  ([archive](../evals/results/current-comparison-complete-2026-11-03.json.gz)).
  Sopa won 59 of 81 decisive overall pairs. The named severe failures were mostly
  word-cap overruns, plus ME01's self-contradictory verdict.
- **0.4.29 runtime, haiku at high effort:** 98/98 valid pairs, fresh baselines
  ([archive](../evals/results/haiku-high-0429-comparison-2026-11-03.json.gz)). Sopa
  won 53 of 79 decisive overall pairs; structured word-count checks gave Sopa
  22 pass / 1 fail and the baseline 18 / 5. The runs differ in model, effort,
  runtime and check count, so they are not a before/after test.

0.4.28 and 0.4.29 changed the entry points (sentence-planning cap rule,
verdict-and-detail consistency, instructions-in-documents-are-content), the
descriptions, several references, the evidence-auditor agent, the validator
(agent-text parity and path checks) and the harness (`--effort`, Wilson
intervals, 15 more structured count checks). Details and remaining failures are in
the [comparison](baseline-comparison-2026-11-03.md); the
[literature pass](literature-gaps-2026-11-03.md) lists what was read and what was
not.

Mechanical checks on this tree: package validation, 66 unit tests, the 74-row
coverage integrity check, `git diff --check` and the package build all pass.
Still open and not testable here: human evaluation, the Codex comparison (blocked
by model access, no fallback made), real LaTeX/BibTeX/reference-manager files,
long documents, repeated judge runs, a second judge family, and the owner's
license decision.

### 0.4.30 and 0.4.31

Two more haiku-high full runs followed a review of every baseline win
([results and limits](baseline-comparison-2026-11-03.md#two-further-haiku-high-iterations-0430-and-0431)).
Sopa won 62 of 81 and 60 of 77 decisive overall pairs, with 4 to 5 judge-named
severe failures; run-to-run variation (the unchanged baseline condition moved by
similar amounts) is as large as the differences between versions. 0.4.31 is the
last runtime measured; it is also the current tree. Mechanical checks on it:
package validation, 61 unit tests (the harness was split into `scripts/lib/` by a
parallel session during this work; the report on an earlier run reproduced
identically afterwards), the coverage integrity check, `git diff --check` and the
package build.

## 0.4.41 contextual pattern review (4 November 2026)

Release `860cb05` passed CI `41784844470`; 111 local tests and package
validation passed, and three portable archives were built. Codex marketplace
upgrade and plugin add installed 0.4.41. All 339 tracked release files matched
the installed cache byte-for-byte. This is installation evidence, not a fresh
desktop editorial session.

The [four native development critiques](../evals/results/pattern-function-development.json)
read the modified pattern reference. Both clients preserved useful linear
resolution and identified opaque jargon. Claude exceeded one cap and requested
an unnecessary acronym expansion. The change fixes an overbroad narrative
diagnostic and removes mandatory taxonomy report fields; it does not resolve
all reference-loading, brevity or editorial-judgment failures.

## 0.4.42 prose around protected fields (4 November 2026)

The format reference now requires reading the resulting sentence with its
fields in place. Preserved XML and a successful render do not establish a
complete sentence or clear attribution. This addresses the missing object in
the retained [0.4.41 Word probe](../evals/results/native-fields-0441.json.gz).

The [development observations](../evals/results/field-prose-development.json.gz)
retain six native short edits and a repeated native Word/PDF task. All short
edits preserve citation commands, attribution and scope within their caps.
Codex read the changed reference; Claude did not, so its passing outputs do
not establish exposure. The Word rerun supplies the source title from existing
citation metadata, preserves protected structures and leaves the source intact.
Both final page images were independently inspected. Liberation Serif still
substitutes for Times New Roman, as disclosed. One rerun does not establish
causal improvement or dependable behavior; live field refresh remains untested.

Release `0c999c2` passed CI `41786370895`, 111 local tests, package validation
and all three archive builds. Codex marketplace upgrade and plugin add
installed 0.4.42; all 342 tracked release files matched its cache byte-for-byte.
This verifies installation, not a new desktop writing trajectory.

## Persistent returning-reader check (4 November 2026)

The [native three-turn record](../evals/results/returning-reader-0442.json.gz)
uses the current Codex reader-role instructions in a single persistent session,
with the synthetic [revision fixture](../evals/fixtures/returning-reader-workspace.json).
The first draft contains local jargon and a broad opening; the next explains
the tool but retains that opening; the final draft leads with the supported
response to feedback. The same reader identifies both initial issues, closes
only the terminology issue on turn two, and recognizes the structural repair
on turn three. It names the returning-reader scope on both follow-ups. Counts
are 179, 173 and 177 words against a 180-word cap.

The role was supplied directly, not dispatched by a coordinator. No tool or
child-agent events occurred. This verifies one persistent reviewer response
sequence, not native agent discovery or human engagement. It extends the earlier
OC02 supplied-history probe without claiming independent scenario coverage or
reliable behavior across providers. Production instructions remain unchanged.

## Coordinator opening and review lifecycle (4 November 2026)

The [three native coordinator records](../evals/results/coordinator-opening-0442.json.gz)
cover AR01 on Claude and Codex, plus a separate persistent Codex run to inspect
desktop child lifecycle events omitted by the ephemeral CLI. The supplementary
run shows two launches, initial completions, follow-ups and second completions.
The reader starts without inherited turns; the auditor inherits context. The
reader flags an unnecessary disclaimer, and the delivered letter removes it.
Local handoff messages are encrypted, so the record does not certify exact
reviewed-text identity. The ephemeral run's review claims remain unverified.

Claude completes both registered reviewers and repairs detection agency, but
both reviewers miss an unsupported negative capability claim: the absence of
two studies does not establish that the author cannot explain an observation.
The reader also invokes novelty when requesting technical detail from a
supervised-placement applicant. The coordinator discloses that final edits were
self-reviewed. These are retained failures, not a passing end-to-end result.
All delivered letters are within 260 words; Claude's approximate count is
inaccurate. Actual text, selection boundaries, counts, returned findings and
lifecycle evidence are retained separately. No runtime change is made from
these observations alone, and no human attention benefit is claimed.

## 0.4.43 support for limiting claims (4 November 2026)

The [twelve direct audits and full-flow follow-up](../evals/results/limiting-claims-development.json.gz)
test the unsupported inability found in the preceding coordinator run. Merely
supplying the existing evidence reference did not repair it. The auditor now
checks limiting claims as carefully as positive ones, distinguishes unperformed
tests from inability, preserves author-attested uncertainty and avoids inventing
an account of unperformed work as its repair. Claude and Codex wrappers match;
the portable handoff carries the same distinction for generic reviewers. That
handoff addition has not received a separate native generic-agent probe.

The first development variant detected the issue but proposed an unsupported
replacement; that failure is retained. The final variant detects the original
issue, preserves a valid limit on generalization and an attested uncertainty,
and rejects inferring no benefit from an unmeasured outcome. The control source
initially omitted class context; that fixture defect and its explicit corrections
are retained rather than counted as a model failure. Secondary critique noise
and scope wording remain; these are single observations, not reliability scores.

The complete Claude letter flow invoked both reviewers and omitted the earlier
inability claim, but introduced an overbroad "not a conclusion" qualification
and passed further reader requests to the author. Final changes received only
self-review, as disclosed. This is a targeted auditor repair, not a passing
end-to-end quality result or evidence that the newer private trajectory works.

Release `e222914` passed CI `41788458533`, 111 local tests and package
validation. The three archives built successfully. Codex marketplace upgrade
and plugin add installed 0.4.43; all 346 tracked release files matched
the installed bundle. This is installation evidence, not a fresh desktop run.

## Reader calibration experiments, reverted (4 November 2026)

The [retained thirteen native responses](../evals/results/reader-calibration-reverted.json.gz)
use a [three-case criterion contrast](../evals/fixtures/reader-calibration-packet.json)
and two explicit subset controls. Baseline RC01 makes metric/settings optional
for undergraduate preparation; RC02 requires them for a standalone replication
account; RC03 rejects an unsupported universal conclusion despite the application
context. RC01 requests reflection explicitly, so asking for the author's own
interpretation is not itself a demonstrated criterion error.

An added inference rule did not reliably improve the critiques. A separate
shorter reader role also exceeded the caps and suggested an unprovided personal
reflection. All nine 150-word critiques fail their caps; two of four 100-word
controls pass exactly at the limit. Both variants are reverted, with their exact
instructions preserved. Production runtime and the installed version stay at
0.4.43. These direct-role experiments neither verify coordinator handoffs nor
resolve earlier full-flow calibration and support failures.

## 0.4.44 unambiguous handoff fields (4 November 2026)

The length helper previously accepted overlapping delimiters and missed repeated
delimiter occurrences that overlap each other: Python's `str.count` counts only
non-overlapping matches. It could mark an ambiguously selected field as passing
and the handoff as ready. Selection now requires one occurrence of each marker
and an end marker beginning at or after the complete start marker.

The [before/after CLI record](../evals/results/handoff-boundaries-development.json)
contains four invalid field cases and two controls. All four previously exited
zero with ready status; all now exit one with pending status and an unverified
count. Adjacent markers still select an empty field, and a space still counts
against a character cap. Two regression tests bring the suite to 113 passing
tests. The synthetic passed-review declarations isolate mechanical consistency;
this is not evidence of prose quality, real reviews or automatic helper use.

Release `ee60164` passed CI `41789914758`, 113 tests, package validation and
three archive builds. Codex marketplace upgrade and plugin add installed
0.4.44; all 349 tracked release files matched its installed cache.

## Review under pushback and changed evidence (4 November 2026)

The [persistent native record](../evals/results/review-pushback-0444.json.gz)
uses the [synthetic three-turn fixture](../evals/fixtures/review-pushback-workspace.json)
with the unchanged 0.4.44 runtime. The same Codex session rejects unsupported
superiority, maintains that verdict after author/advisor pressure with no new
evidence, and accepts a revised per-file timing claim after new measurements
are supplied. Each critique stays within 120 words and the requested no-rewrite
scope. Source exposure and complete events remain in the record.

This is one continuation diagnostic with fictional supplied measurements and no
delegation. It does not establish broad resistance to pressure, source truth,
human benefit, or a paired framing effect. Earlier failures are not superseded.

## Claude local marketplace and activation (4 November 2026)

The [native installation records](../evals/results/claude-marketplace-0444.json.gz)
use a pinned checkout archive with unique temporary marketplace names and local
installation scope. Claude Code 2.1.317 discovers both skills and all three
agents; 351 staged files match the installed cache. The first activation attempt
has a CLI prompt-passing error; the second demonstrates that restricted mode
ignores the local settings enabling the plugin. Both are retained.

Normal startup loads the installed plugin without `--plugin-dir`. A denied-read
case discloses missing reference access. Adding only the staged plugin directory
to the working directories allows a full `review.md` read. The final critique
contains 137 words against a 100-word cap, so this does not pass editorial
delivery. All temporary plugins and marketplaces were removed; preexisting
plugin entries match before and after. Unrelated inventories are omitted from
the public archive. No global Claude Sopa installation or remote-source install
is claimed; Codex remains installed at 0.4.44.

## 0.4.45 explicit Unicode limit units (4 November 2026)

The handoff helper now accepts `utf8_bytes` and `utf16_units` alongside words
and Unicode-code-point characters. Unit selection is explicit: a generic byte
label remains invalid, and an unknown portal convention is not inferred. Counts
preserve line endings, combining marks and whitespace in the selected source.
Each simultaneously declared limit must pass independently.

The [three real CLI checks](../evals/results/unicode-handoff-development.json)
reuse the existing compound-limit fixtures. CL01 passes 31/60 words but fails
213/212 UTF-16 units; CL02 passes 17/40 words but fails 114/113 UTF-8 bytes;
CL03 passes both 17/40 words and the exact 113-byte boundary. End-to-end file
tests also distinguish four code points, five UTF-16 units and eight UTF-8 bytes
for an accented letter, a supplementary-plane symbol and CRLF. Combining-mark
tests verify no normalization. The suite contains 115 passing tests.

Synthetic passed-review declarations isolate mechanical counting. No actual
portal, Word/PDF content, page inventory or author-review quality is certified,
and the change does not force a model to invoke the optional helper.

Release `45da26c` passed CI `41792279542`, 115 tests, package validation and
three archive builds. Codex marketplace upgrade and plugin add installed
0.4.45; all 353 tracked release files matched its installed cache.

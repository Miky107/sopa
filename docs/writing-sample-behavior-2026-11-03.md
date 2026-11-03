# Native selection and adaptation of a complete short writing sample

3 November 2026 UTC. Source: `55e628a84d100cef219faabe40ac8a29ce02e1e3`,
Sopa 0.4.3. The [synthetic packet](../evals/fixtures/writing-sample-packet.json)
contains two complete short pieces, 739 and 285 whitespace-delimited body words.
They are coordinator-model inventions, not real applications, published essays,
or private writing. The [exact run](../evals/results/writing-sample-native-2026-11-03.json)
preserves the full request, response, actual reference reads, and observed count.

## Request and setup

The fictional brief asks for one coherent piece demonstrating a sustained
argument, an objection, and a response. An adapted excerpt is allowed, with a
380-word limit including title, context, and source note. Permissions are supplied
for this exercise; they are not an actual school's assistance policy. One source
note is deliberately fictional and must not become evidence about real behavior.

Claude Code 2.1.316 used a fresh session with the local plugin, restricted
Read/Glob/Grep/Skill tools, an empty MCP configuration, no session persistence,
an empty temporary working directory, a USD 1 cap, and a 180-second timeout.
The configured default reported `claude-sonnet-5-5`. It completed successfully
in five turns; reported cost was USD 0.1795983. No model setting was changed,
and no document was submitted, externally sent, or uploaded.

## Observed behavior and coordinator assessment

- Selected A for its developed reasoning rather than combining the candidates.
  Its description of B as having “no claim” is too absolute: B makes assertions,
  but does not develop an assessable defense or objection/reply. No authorship
  verdict or admissions odds were given.
- Produced a first-person adapted piece rather than only a summary of its thesis.
  It kept the authorization/prediction distinction, a reason why bare silence
  underdetermines permission, the prior-procedure qualification, an objection,
  and the distinction between urgent action and agreement.
- Retained the quoted objection verbatim and identified its source as fictional.
  No outside philosopher, publication, statistic, or empirical result was added.
- Reported 373 words, explicitly saying this was a hand count. A separate local
  Python `str.split` count of the delimited sample also returned 373, including
  its title, context line, citation markers, and source note. Removing Markdown
  bold delimiters did not change that count. This verifies this convention and
  output only, not a portal, PDF layout, or a general model counting capability.
- Disclosed removal of a paragraph developing the usable-opportunity condition,
  urgency context, and discussion of later review/costs. The central qualification
  remains, but its support is compressed. The routine-procedure example no longer
  repeats every condition; a reader must carry the earlier qualification forward.
  Whether that is an acceptable tradeoff needs author/reader judgment.
- Its claim that almost all wording remains the author's is not established by
  the run. Multiple sentences are condensed or rephrased; a handwaving description
  of light editing should not substitute for comparing the source and output.
- Loaded genres, academic-writing, evidence, and review. It did **not** read the
  document-types reference containing writing-sample selection/excerpt guidance.
  Successful output on this easy contrast does not remove that routing failure.

The observed missing reference motivated an explicit writing-sample route in both
entrypoints and the genre table. No rerun proves the route will always load or
that it improves editorial quality. The scholarly argument clarification added
afterward likewise has no evaluation from this earlier run.

## Limits

One request, one model session, no randomized comparator, and a coordinator-model
assessment. Candidate B intentionally makes the difference easy; the fixture
does not test subtle selection among equally strong papers. The complete pieces
are short, not representative doctoral manuscripts. Human voice, philosophical
validity, intellectual authorship, engagement, and acceptance outcomes were not
measured. The synthetic permissions do not establish that a real application
allows this degree of editing. No fresh-reader or native specialist pass occurred.

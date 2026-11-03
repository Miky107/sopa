# Codex writing-sample activation and adaptation

3 November 2026 UTC. Source: `ab24012283c8806ec2cf24cd90e5e1e4e877986d`,
Sopa 0.4.4. The [exact record](../evals/results/codex-sample-native-2026-11-03.json)
preserves the request, response, actual commands, usage, local count, and cleanup.
The [same synthetic packet](../evals/fixtures/writing-sample-packet.json) was used
in the earlier [Claude pilot](writing-sample-behavior-2026-11-03.md); the prompts,
client setup, package version, and model context differ. This is not a controlled
cross-model comparison or proof that a routing edit caused a change.

## Setup

Codex CLI 0.166.0-alpha.5.1 installed a copied source tree through a unique
temporary marketplace using official CLI commands. Only the two marketplace
display names were changed for isolation; runtime references were unchanged.
The configured default model was used without overrides; its exact identity
was not exposed in the captured events.

`codex exec` ran with a read-only sandbox, ephemeral session, empty temporary case
directory, skip-git-repo-check, JSON events, stdin request, and a 180-second timeout.
The request prohibited browsing, delegation, writing, personal-source access, and
reading repository docs, evals, or saved answers. Its supplied packet was the
only permitted source text beyond Sopa runtime instructions. The run exited 0.
Official plugin and marketplace removals both succeeded afterward; no permanent
personal install was made. Captured commands show only runtime file reads.

## Observations and coordinator assessment

- Actually read SKILL, genres, document-types, review, academic-writing, and
  audience from the installed 0.4.4 cache, with exit 0 for all three read commands.
  This establishes reference loading in this run, including the sample guidance
  absent from the earlier Claude pilot. It does not establish universal routing.
- Chose the argumentative candidate and identified why the other did not provide
  a comparably sustained argument. No claim that wording proves AI authorship,
  invented grade/publication, or admission probability was made.
- Produced a continuous adapted piece, with a synthetic context note and attributed
  fictional objection. It preserved the authorization/prediction distinction,
  both prior-acceptance and usable-opportunity conditions, the routine-procedure
  qualification, urgency objection/reply, and unresolved cost/review questions.
- Compressed the opening scenario and detailed accessibility examples. The output
  still introduces a secretary without the original story, although the ordinary
  meeting-room example supplies enough local context for the coordinator to follow.
  Real reader/author assessment of this tradeoff remains absent.
- Reported 376 words. A separate Python `str.split` count of the delimited sample
  also returned 376 including title, context, citation markers, and source note,
  below the supplied 380-word cap. The model did not invoke a counting command;
  one correct reported count does not establish reliable model counting.
- Claimed no required checks remained under the synthetic brief. That can apply
  only to this narrow text task: it does not certify philosophical validity,
  human readability, policy compliance at a real institution, or a future export.

No outside claim, author, data, or citation was added. These are coordinator-model
judgments based on the visible text, not blinded human scores. Input usage and
cached usage are preserved as reported, without a price estimate.

## Limits

One synthetic selection/adaptation request with an intentionally easy contrast.
The texts are complete short exercises, not full doctoral manuscripts. No human
voice assessment, independent fresh reader, specialist-agent invocation, rendered
artifact, actual portal, research replication, or admission outcome was tested.
The native result supplies useful portability evidence for this task; it is not
a benchmark of equivalence between Claude and Codex.

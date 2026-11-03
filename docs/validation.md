# Validation record

Version 0.2.1, 2 November 2026. Checks were performed in the development checkout.
No global skills/agents were installed, no account upload was attempted, and no
private writing was copied into this repository or distribution archives.

## Observed checks

| Check | Result |
| --- | --- |
| Offline package validator | Passed: matching manifest identity/version, two skill entries, local links, three native-agent adapter pairs, TOML parsing |
| Skill Creator validator on both skill folders | Passed |
| Claude Code 2.1.316 manifest validation | Validation passed for local plugin loading |
| Four distribution unit tests | Passed: standalone reference resolution, reproducible archives, exclusion of unrelated/private fixture files, skills-only plugin boundaries |
| Distribution build | Produced two standalone skill archives and one skills-only plugin archive |
| Repository content audit | English documentation/instructions; no supplied personal case identifiers or local home-directory paths found |

The standalone skill archives include all twelve shared references. The review
archive rewrites sibling references to local bundled references. Unit tests inspect
the built archives, rather than assuming source-folder link checks establish
independent upload portability. The allowlist prevents arbitrary adjacent Markdown
files or native hooks/agents from entering these distributions. It cannot certify
that maintainers never put private material into an intentionally distributed file.

Claude's separate directory checks still report a missing license and missing
icon, plus advice to provide actual marketplace installation instructions. No
marketplace exists for this checkout. No license was selected on behalf of its
owner. These findings do not invalidate local loading; they must be resolved for
public directory submission.

## Not yet established

- Acceptance of standalone ZIP uploads or plugin import in ChatGPT web.
- Live discovery/reference loading and editorial behavior in fresh host sessions.
- Native-agent loading and actual tool surfaces on each client.
- Codex portable manifest validation by a host/importer rather than local checks.
- The 45 [editorial scenarios](../evals/scenarios.md), cross-model comparisons, or
  blinded human assessments. Mechanical archive cases have separate unit tests.
- Scientific validity, improved acceptance outcomes, or authorship detection.
- Export quality: no final manuscript or application PDF/DOCX was generated.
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

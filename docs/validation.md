# Validation record

Version 0.2.2, 2 November 2026. Checks were performed in the development checkout.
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

The standalone skill archives include all twelve shared references. The review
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
- Model-driven reference loading and editorial behavior in fresh host sessions.
- Native-agent execution and actual tool surfaces on each client; installation
  verified files, without invoking model-backed reviewers.
- Universal public-directory review. Native Codex accepted the source marketplace
  and portable plugin during the temporary installation test.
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

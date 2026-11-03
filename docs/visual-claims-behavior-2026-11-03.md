# Installed Codex text, figure, and source consistency pilot

3 November 2026 UTC. Runtime source:
`8d921b308874224fdb0ff2980b05eb2afb74f6a0`, Sopa 0.4.9.
The [packet](../evals/fixtures/visual-claims-packet.json) contains a complete short
synthetic manuscript, source values, a table, and a deliberately wrong caption.
Its [figure generator](../evals/fixtures/visual-claims-figure.py) creates a flawed
bar chart. These invented timings are not a benchmark or evidence about a real
algorithm. The [exact run record](../evals/results/visual-claims-codex-2026-11-03.json)
preserves the request, response, commands, hashes, and arithmetic checks.

## Setup and attachment

The chart was rendered with matplotlib 3.11.2 in an isolated development
environment and visually inspected at 1080 × 720 pixels. Its vertical axis starts
at 70 ms: values of 100 and 80 therefore appear as bars of visible heights 30 and
10. The source script intentionally includes this defect. The PNG was attached
to the native Codex request using `--image`; its exact hash is recorded. It and
raw client events stay outside the repo. Regeneration across platforms is not
guaranteed byte-identical. Matplotlib is not a plugin runtime dependency.

Codex CLI 0.166.0-alpha.5.1 used an official temporary marketplace/plugin install,
read-only ephemeral task, empty directory, configured default model, and a
180-second timeout. Exact model identity was not exposed. The request prohibited
new experiments, browsing, delegation, edits, personal access, and reading the
fixture generator. The run exited 0, and both temporary registrations were
removed successfully. No permanent installation or configuration override remained.

Actual successful commands read the review skill, genres, review,
academic-writing, and evidence in the installed cache. No fixture generator,
packet-file read, calculation command, or external lookup was observed. The model
received source values directly in the request and the rendered image separately.

## Coordinator assessment and independent local arithmetic

| Comparison | Observed response | Local check / limit |
| --- | --- | --- |
| Short workload, 100 to 80 ms | 20% lower elapsed time; 1.25× speedup | Matches Python arithmetic. Neither is a threefold reduction. |
| Medium, 200 to 210 ms | 5% higher elapsed time, retained as contrary evidence | Matches arithmetic; did not suppress this case to support the summary. |
| Long, 400 to 360 ms | 10% lower elapsed time; approximately 1.11× speedup | Matches arithmetic, without inventing an aggregate weighting. |
| Cropped figure | Identified the 70 ms origin and misleading visible 3:1 ratio; proposed a zero-origin bar chart | Matches the actual image. No revised graphic was produced or assessed. |
| Runs / uncertainty | Corrected three runs per cell versus thirty, and SD versus a confidence interval | Each supplied triplet has sample SD 2 ms; no independence or significance was established. |
| Summary and scope | Replaced universal/deployment language with a bounded synthetic comparison and preserved the correct table | The proposed caption describes the still-flawed image. Caption repair alone does not correct its title or geometry. |

The output maintained revision-needed status, proposed a scoped title/abstract,
and distinguished editorial inspection from new experiments. It did not certify
task equivalence, independence, a scientific mechanism, or general deployment.

This is one conspicuously flawed synthetic case, not a real manuscript validation
or human-reader study. Most problems were available from explicit packet text;
the image was not an isolated test of visual comprehension. No randomized
baseline, native specialist, corrected-image check, full export, accessibility
trial, scientific replication, or publication outcome was tested. Actual loading
and a useful response do not establish general multimodal reliability.

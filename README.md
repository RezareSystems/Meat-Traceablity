# MLA Red Meat Traceability — Draft Controlled Vocabulary

Draft controlled vocabulary for red meat traceability (MLA project V.ISC.2629), published here for review by the technical working group. It is designed to align with the UN Transparency Protocol (UNTP) and related Australian standards.

## Current focus: conformance assessments

Each assessment follows the UNTP conformity assessment model: the type of object assessed, the conformity topics it covers, its criteria and its performance metrics (determinations, measures and scores).

- **Start here:** [Conformance Assessments](docs/assessments/README.md)
- **Assessment list (JSON):** [`docs/index/assessments.json`](docs/index/assessments.json)
- **One JSON and one markdown file per assessment:** [`docs/assessments/`](docs/assessments/)

The JSON files are the source; the markdown pages are generated from them. The JSON follows the draft schemas in `src/schemas/` (`ConformanceAssessments.json` for the list and `ConformanceAssessmentDetails.json` for each assessment).

## Status

Draft. Items marked *Proposed* or *Provisional* are for the working group to confirm.

## How to review

1. **Comment on a line:** in the pull request, open *Files changed* and comment on the exact line you want to discuss.
2. **Raise an issue:** quote the ID (e.g. `AU-ASMT-01-C2`), what you propose and why.

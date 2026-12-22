# Changelog

Significant changes to the skill, including coding rules, evidence policy, input/output schema and validation, must be recorded here.

## Documentation and repository setup — 2026-12-22

- Added English and Simplified Chinese README files explaining the scope, classification framework, usage and validation.
- Added project maintenance and reproducibility instructions, including the requirement to record significant changes in this changelog. Consolidated them into the standard `AGENTS.md` file and corrected both README references.
- Added Git exclusions for local environments, caches, credentials and research CSV files.
- Coding version remains 1.3.0 because the classification protocol and validator are unchanged.

## v1.3.0
- Auto-detect question column; require ID and Order/序号.
- Remove CONTEXT_SOURCE; add REVIEW_REASON.
- Allow necessary direct same-letter references only; evidence includes source order.
- Validator checks schema, preservation, label logic and literal same-letter evidence; semantic necessity remains a manual check.

## v1.2.0
- Replaced PDF/TXT extraction and Excel output with pre-extracted first-round question CSV input and CSV output.
- Preserve all source fields and rows; append exactly 31 fields; no metadata enrichment or extra sheets/files.
- Strict question-cell-only evidence policy; no external retrieval or cross-row context.
- Added definitions and formats for five audit fields and derived INNOVATION.
- Updated validator for CSV schema, source preservation, evidence quotations and three-valued logic.

## v1.1.0
- D1–D5 evaluated for every question; INNOVATION derived with three-valued OR.
- Twenty auxiliary labels conditional on derived relevance.
- Added executable label consistency test.

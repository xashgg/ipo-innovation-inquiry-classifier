# IPO Innovation Inquiry Classifier

[简体中文](README.zh-CN.md) | [Skill instructions](SKILL.md) | [Coding manual](references/codebook.md) | [Changelog](CHANGELOG.md)

An AI agent skill for classifying innovation-related questions in initial public offering (IPO) regulatory inquiry letters from China and the United States. It supports question-level empirical research on regulatory scrutiny of innovation, using a consistent multi-label coding framework across jurisdictions.

Current coding version: **1.3.0**.

## Classification framework

| Core dimension | Scope |
| --- | --- |
| D1 — Technical substance | Novelty, technological advances, quality and feasibility |
| D2 — Investment and development | R&D spending, personnel, projects and development capabilities |
| D3 — Protection and appropriability | Patents, proprietary technology, ownership and licensing |
| D4 — Disclosure credibility | Completeness, accuracy, consistency and credibility of innovation disclosures |
| D5 — Implementation and commercialization | Adoption, scaling, innovation revenue and commercialization |

The skill also codes 20 auxiliary labels covering innovation attributes, accounting and economic domains, evidence types and regulatory actions. All predicted labels use `0` (absent), `1` (supported) or `9` (unresolved). `INNOVATION` is derived from D1–D5: any 1 yields 1, all 0 yield 0, and other combinations yield 9.

The framework is a research adaptation informed by Glaeser and Lang (2024), *Journal of Accounting and Economics*, 78, 101720. Detailed definitions and boundary cases appear in the [coding manual](references/codebook.md).

## Input and output

Provide a UTF-8 or UTF-8 BOM CSV with one pre-extracted first-round regulatory question per record. Required columns are `ID`, exactly one of `Order` or `序号`, and exactly one of `comment` or `问题`. First-round status is supplied by the researcher.

The output is a separate UTF-8 BOM CSV (`<stem>_classified.csv`) preserving all source records and columns and appending exactly 31 fields: 25 predicted labels, one derived `INNOVATION` label and five audit fields. Audit fields capture verbatim evidence, coding notes, the manual review flag and reason, and coding version.

The agent uses only the supplied question text and necessary, explicitly referenced questions in the same letter. External retrieval and metadata enrichment are prohibited under the coding protocol.

## Usage

1. Provide the skill directory to a compatible AI agent or install it in the agent's skill directory.
2. Supply the question-level CSV and ask the agent to classify it using `ipo-innovation-inquiry-classifier`.
3. Review records with `REVIEW_REQUIRED=1` and validate the completed CSV.

The bundled validator uses the Python standard library. From the repository root, in a project-specific environment, run:

```sh
uv run --locked python scripts/validate_labels.py input.csv input_classified.csv
```

For a new local uv environment, first initialize it with `uv init --bare --python 3.11` and `uv sync`. Reuse an existing project environment if one is already configured. Running the validator without CSV arguments checks the 243 core-label combinations. The validator verifies schema, preservation, label consistency and literal evidence; semantic classification and reference necessity require review by the researcher.

## Repository files

- [SKILL.md](SKILL.md) — agent workflow and exact classification contract.
- [references/codebook.md](references/codebook.md) — variable definitions, coding rules and examples.
- [scripts/validate_labels.py](scripts/validate_labels.py) — structural validation utility.
- [AGENTS.md](AGENTS.md) — project maintenance and agent instructions.
- [CHANGELOG.md](CHANGELOG.md) — version history and significant changes.

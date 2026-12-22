# IPO 问询函创新维度分类 Skill

[English](README.md) | [Skill 使用规范](SKILL.md) | [编码手册](references/codebook.md) | [变更日志](CHANGELOG.md)

本项目是一项 AI Agent Skill，用于对中国和美国监管机构首次公开发行（IPO）首轮问询函中已提取的问题进行创新维度分类，支持跨市场监管创新问询的实证研究。分类以单个问询问题为单位，采用统一的多标签编码框架。

当前编码版本为 **1.3.0**。

## 分类框架

| 核心维度 | 分类范围 |
| --- | --- |
| D1 创新实质与技术质量 | 新颖性、技术进步、性能与可行性 |
| D2 创新投入与研发能力 | 研发支出、研发人员、项目及研发能力 |
| D3 创新保护与可占有性 | 专利、专有技术、权属及许可 |
| D4 创新披露与可信度 | 创新披露的完整性、准确性、一致性及可信度 |
| D5 创新实施与商业化 | 创新应用、规模化、创新收入及商业化 |

此外，Skill 设置了 20 个辅助标签，覆盖创新属性、会计与经济领域、证据类型及监管行为。预测标签取值为 `0`（不涉及）、`1`（有证据支持）或 `9`（无法确定）。`INNOVATION` 由 D1–D5 推导：任一维度为 1 则为 1，全部为 0 则为 0，其余组合为 9。

分类框架参考 Glaeser 和 Lang（2024），*Journal of Accounting and Economics*, 78, 101720，并根据研究目的进行了调整。变量定义和边界案例见[编码手册](references/codebook.md)。

## 输入与输出

输入为 UTF-8 或 UTF-8 BOM 编码的 CSV，每条记录对应一个已提取的 IPO 首轮监管问询问题。必须包含 `ID`、`Order` 与 `序号` 中恰好一列、`comment` 与 `问题` 中恰好一列。首轮问询身份由研究者提供。

输出为独立的 UTF-8 BOM CSV（`<stem>_classified.csv`），完整保留原始记录、字段及顺序，并按固定顺序追加 31 列，包括 25 个预测标签、1 个派生标签 `INNOVATION` 和 5 个审计字段。审计字段记录原文证据、编码说明、人工复核标记及原因、编码版本。

分类依据仅限当前问题文本，以及同一问询函中被明确引用且对理解当前问题有必要的其他问题。编码规范禁止外部信息检索和元数据补充。

## 使用方法

1. 将 Skill 目录提供给兼容的 AI Agent，或安装到该 Agent 的 Skill 目录中。
2. 提供问题级 CSV，要求 Agent 使用 `ipo-innovation-inquiry-classifier` 执行分类。
3. 对 `REVIEW_REQUIRED=1` 的记录进行人工复核，并验证分类结果。

验证脚本仅使用 Python 标准库。在项目根目录下，通过独立的项目环境运行：

```sh
uv run --locked python scripts/validate_labels.py input.csv input_classified.csv
```

如需首次创建 uv 环境，先运行 `uv init --bare --python 3.11` 和 `uv sync`；已配置环境的项目应复用现有环境。不传入 CSV 参数时，脚本会检查 243 种核心标签组合。验证脚本检查字段结构、源数据保留、标签逻辑及原文证据；语义分类与跨问题引用的必要性仍需研究者复核。

## 项目文件

- [SKILL.md](SKILL.md) — Agent 分类流程、证据规则和输入输出规范。
- [references/codebook.md](references/codebook.md) — 变量定义、编码规则和案例。
- [scripts/validate_labels.py](scripts/validate_labels.py) — CSV 结构和标签一致性验证。
- [AGENTS.md](AGENTS.md) — Agent 与项目维护规范。
- [CHANGELOG.md](CHANGELOG.md) — 版本历史及重要变更记录。

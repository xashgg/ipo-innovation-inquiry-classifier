# Coding manual v1.3.0

All labels are multi-label, 0 absent, 1 supported, 9 genuinely unresolved. Code the regulator’s request, not issuer quality. All auxiliary labels require an innovation nexus. A1 concerns public disclosure; D4 concerns quality/credibility or disclosure strategy, not every disclosure request. Evidence labels require the relevant information form to be substantively requested or evaluated, not incidental mentions.

| Variable | Definition | Include | Exclude |
|---|---|---|---|
| D1_TECHNICAL_SUBSTANCE | 创新实质与技术质量 | 新颖性、技术进步、性能、可行性、核心技术实质 | 普通产品规格、行业地位或营销描述 |
| D2_INVESTMENT_DEVELOPMENT | 创新投入与研发能力 | 研发费用及会计处理、人员、项目、设施、组织、研发计划和临床开发进度 | 一般资本开支、普通员工或运营预算 |
| D3_PROTECTION_APPROPRIABILITY | 创新保护与可占有性 | 创新专利、商业秘密、技术权属、许可使用权、外部技术依赖、侵权或模仿风险 | 普通商标、客户名单或无创新关联的合同 |
| D4_DISCLOSURE_CREDIBILITY | 创新披露与可信度 | 创新披露的完整性、准确性、一致性、证据支持、保密策略本身被审查 | 仅以补充披露为措辞的D1/D2/D3/D5问题 |
| D5_IMPLEMENTATION_COMMERCIALIZATION | 创新实施与商业化 | 创新产品采用、工艺应用、规模化、创新收入、技术转让或商业化合作 | 普通销售、市场扩张、非创新产品 |
| ATTR_NOVELTY | 新颖性 | 明确比较新想法或新应用与既有技术 | 仅性能好、专利存在或产品新上市 |
| ATTR_NONRIVALRY | 非竞争性 | 同一知识可被多个主体或场景同时使用且不耗减 | 普通产能扩张、网络效应或规模经济 |
| ATTR_PARTIAL_EXCLUDABILITY | 部分排他性 | 明确涉及无法完全阻止模仿、扩散、逆向工程或保护局限 | 仅专利数量、权属或许可存在 |
| A1_DISCLOSURE | 披露 | 创新相关公开披露的要求或策略 | 仅要求非公开补充资料或普通披露 |
| A2_FINANCIAL_REPORTING | 财务报告 | 创新相关确认、计量、资本化、减值或收入确认 | 普通会计事项 |
| A3_MANAGEMENT_CONTROL | 管理与控制 | 创新预算、监督、内部控制、研发激励或决策权 | 普通公司治理 |
| A4_TAXATION | 税收 | 研发税收抵免、创新税务或IP转移定价 | 普通税务 |
| A5_FINANCING_CONTRACTING | 融资与契约 | 创新融资、研发合作、技术许可契约或权利义务 | 普通客户合同或一般融资 |
| E1_RD_RECORDS | 研发记录 | 研发支出、人员、项目数据或记录被要求或审查 | 普通成本或人员记录 |
| E2_PATENT_DOCUMENTS | 专利证据 | 专利清单、状态、权利范围或专利文件 | 泛称知识产权而无专利证据 |
| E3_TRADE_SECRETS_PROPRIETARY_TECH | 商业秘密与专有技术 | 专有技术细节、保密措施或商业秘密证据 | 普通技术名词或非创新秘密 |
| E4_NARRATIVE_DISCLOSURE | 叙述性披露 | 创新叙述、描述或解释本身作为信息形式 | 仅要求数值或文件，不要求叙述 |
| E5_SCIENTIFIC_CLINICAL_EVIDENCE | 科学及临床证据 | 实验、测试、论文、临床数据或科学验证 | 普通产品营销或未要求科学证据 |
| E6_IMPLEMENTATION_EVIDENCE | 实施证据 | 创新产品、生产、客户采用或收入数据 | 普通销售数据 |
| E7_FINANCIAL_ACCOUNTING_RECORDS | 会计记录 | 创新相关财报、账簿或会计对账 | 普通财务记录 |
| E8_CONTRACTS_LEGAL_DOCUMENTS | 合同法律文件 | 创新合同、许可协议、权属法律文件 | 普通商业合同 |
| S1_INFORMATION_REQUEST | 信息请求 | 要求解释或提供创新相关事实 | 仅涉及非创新事项 |
| S2_EVIDENCE_SUBSTANTIATION | 证据验证 | 要求支持材料、量化证据或验证 | 单纯解释，无证据要求 |
| S3_SUBSTANTIVE_CHALLENGE | 实质质疑 | 明确挑战创新声明、合理性或矛盾 | 中性询问或例行补充 |
| S4_REMEDIATION | 纠正修改 | 明确要求修订、纠正或补充公开披露/风险说明 | 仅要求私下解释或提供资料 |

## Illustrative boundary cases (synthetic, not actual letters)

- 普通客户合同及收入确认：D全部0，INNOVATION=0，辅助全部0。
- 解释研发费用资本化：D2=1，A2=1，S1=1；若要求对账则E1/E7/S2=1。
- Explain how your technology differs from prior approaches: D1=1, ATTR_NOVELTY=1, S1=1; D4=0 absent credibility concern.
- 说明核心专利权属及提供许可协议：D3=1，A5=1，E2/E8=1，S1=1；部分排他性不自动为1。
- Explain whether competitors can reverse engineer the invention: D3=1, ATTR_PARTIAL_EXCLUDABILITY=1.
- 同一算法可在多个主体同时使用且互不影响：若问询明确关注该特征，D1=1，ATTR_NONRIVALRY=1。
- Revise prospectus to reconcile inconsistent R&D claims: D2/D4=1, A1=1, S4=1; S3=1 if explicit challenge.
- 说明创新工艺的量产及收入：D5=1，E6=1，S1=1。
- Generic trademark ownership: all zero absent innovation nexus.
- 缺失上下文导致无法判断技术是否创新：相关D=9；无其他D=1时INNOVATION=9，辅助全9。
- D=[1,9,0,0,0] -> INNOVATION=1; assess auxiliary labels and flag review.
- D=[0,0,0,0,0] -> INNOVATION=0; auxiliary all zero.

Unmentioned labels in positive examples must still be assessed from actual text; examples are not exhaustive gold labels.


## Derived variable and audit fields

Only the current `comment` or `问题` cell and necessary, explicitly referenced questions in the same ID group are evidence. Resolve direct references by unique Order/序号 within the same CSV; no external retrieval, unrelated rows, recursive references or metadata inference. Code the current request, not the referenced question as a whole.

| Field | Definition and construction | Allowed values / example |
|---|---|---|
| INNOVATION | Derived three-valued OR of D1–D5; any 1 wins, all 0 gives 0, otherwise 9. | 0 / 1 / 9 |
| LABEL_EVIDENCE | JSON object mapping each positive predicted label to a nonempty array of objects with `order` (original order string) and `quote` (exact contiguous quotation). The order must identify the current row or an explicitly referenced, necessary question within the same ID. Shared quotations allowed. No keys for 0/9 or derived INNOVATION; no invented or translated quotes. | `{"D2_INVESTMENT_DEVELOPMENT":[{"order":"1","quote":"研发费用"}]}`; `{}` if no positive labels |
| CODING_NOTE | Brief explanation of classification rationale, borderline exclusions, missing context or taxonomy gaps; identify affected labels and why unresolved. Optional; explain substantive coding decisions; REVIEW_REASON separately records mandatory review reasons. No external facts. | `D3=9：未说明所指技术是否为创新。` |
| REVIEW_REQUIRED | Binary flag: 1 whenever any of the 26 labels is 9, question is empty, or material ambiguity/coverage concern remains; otherwise 0. A positive INNOVATION does not cancel review. | 0 / 1 |
| REVIEW_REASON | Specific reason for manual review, including affected labels and missing/ambiguous reference where relevant. Required if REVIEW_REQUIRED=1; otherwise empty. | `D3=9：引用问题3不存在。` |
| CODING_VERSION | Fixed version of coding instructions, not date or model name. | `1.3.0` |

For blank question cells, all 26 labels are 9, LABEL_EVIDENCE is `{}`, REVIEW_REASON explains missing text, REVIEW_REQUIRED=1. For ordinary noninnovation questions, all 26 labels are 0, LABEL_EVIDENCE is `{}`, and REVIEW_REQUIRED=0 unless a separate material concern is documented. For positive rows assess all auxiliary labels; do not treat unmentioned information as unresolved unless necessary to decide the label. All quotations must be literal substrings of the identified source cell, including original language and punctuation. For cross-row evidence, CODING_NOTE must identify the explicit reference in the current question and explain why it is needed. Example: current order 4 says “请结合问题3说明该技术的权属”; order 3 describes a novel process. D3 may be positive using both quotations, but do not inherit unrelated labels from order 3. If question 3 is absent or ambiguous, flag review if the missing context affects classification.

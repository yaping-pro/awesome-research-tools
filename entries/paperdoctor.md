---
slug: "paperdoctor"
name: "PaperDoctor"
repo: "QinghongLin/paperdoctor"
category: "audit"
category_label: "自查与核验"
scenario_key: "paper-code-consistency"
scenario: "我有论文也有代码，怕数字对不上"
license: "MIT"
license_status: "declared"
install: "按 README 安装并配置 PDF 解析凭证"
os: ["any"]
requires: ["Python 3", "Mathpix 或 MinerU 凭证"]
limits:
  - "依赖 PDF 解析质量，公式与表格易漏"
  - "不做投稿合规检查"
claims_checked: []
stars: 257
last_push: "2026-12-21"
status: "active"
verified_by: "steven"
verified_at: "2026-12-23"
related:
  zlab-ai-paper-checking: "规范体检"
---

# paperdoctor

**处境**：我有论文也有代码，怕数字对不上

## 交付什么

- **来源**：[`QinghongLin/paperdoctor`](https://github.com/QinghongLin/paperdoctor)（牛津、斯坦福、NUS、华盛顿大学、剑桥等研究者联合开发）
- **简介**：面向“论文 PDF + 代码库”的循证式论文核查 Agent Skills 套件（共 11 个阶段性 Skill，包含 `prepare-paper`、`read-claim`、`read-txt`、`read-vis`、`read-bib`、`read-code`、`read-theory`、`read-prior`、`read-exp`、`run-exp`、`vis-preview`），最终生成左（PDF 页面）中（代码）右（问题与证据）三栏交互式 HTML 审查报告。
- **适合什么时候用**：
  - **代码与论文联动核验**：比 `zlab-ai-paper-checking` 更重、更深，特别适合**带开源代码的实证类论文**——检查论文里的数字、公式、引用和实验描述是否与实际代码库一致，甚至在人工授权后实际重跑实验对比结果。
- **不适合 / 注意事项**：PDF 解析依赖 Mathpix 或 MinerU API 凭证；重跑实验（`run-exp`）需要本地算力与运行环境；如果只是快速检查纯 LaTeX 文稿规范，用 `zlab-ai-paper-checking` 更轻量。

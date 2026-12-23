---
slug: "biomcp"
name: "BioMCP"
repo: "genomoncology/biomcp"
category: "domain"
category_label: "领域专用"
scenario_key: "biomedical-data-query"
scenario: "我只想快速查文献/变异/通路/药物/临床试验"
license: "MIT"
license_status: "declared"
install: "cargo install 或下载 release 二进制（PyPI 包名 biomcp-cli）"
os: ["any"]
requires: ["单个二进制"]
limits:
  - "Europe PMC 常超固定 12s 超时（issue #297）"
  - "GWAS trait 只做精确标签匹配（#296）"
  - "上游数据源许可不一，部分限商用/临床"
claims_checked: []
stars: 704
last_push: "2026-12-21"
status: "active"
verified_by: "steven"
verified_at: "2026-12-23"
related:
  tooluniverse: "重工具链"
  scientific-agent-skills: "通用库手册"
---

# biomcp

**处境**：我只想快速查文献/变异/通路/药物/临床试验

## 交付什么

- **来源**：[`genomoncology/biomcp`](https://github.com/genomoncology/biomcp)（MIT，Rust 编写）
- **简介**：**一个二进制、一套命令语法**打通 72 个生物医学公开数据源（PubMed、PubTator3、Europe PMC、ClinVar、OncoKB、Reactome、ClinicalTrials.gov 等，另有 10 个源内嵌在其它源的回答里）。既能当 CLI 用，也是 MCP Server，可直接挂进 Claude Code / Codex / Claude Desktop；自带 `biomcp skill list` 的成套工作流。检索文献时在 PubTator3 / Europe PMC / PubMed 之间并行展开并按 PMID/PMCID/DOI 去重，还能从基因、变异、药物、疾病、通路、蛋白、文章之间直接跳转（pivot），不用重建筛选条件。
- **适合什么时候用**：
  - 生信 / 肿瘤 / 转化医学：不想为每个数据库记一套 API，也不想为了查一次 ClinVar 装整套 Python 科学栈。
  - 需要本地队列统计：`study` 子命令对下载好的 cBioPortal 风格数据做 cohort / survival / compare / co-occurrence，并直接出终端、SVG、PNG 图。
- **注意事项**：
  - **PyPI 包名是 `biomcp-cli`，不是 `biomcp`**（`uv tool install biomcp-cli` 或 `curl -fsSL https://biomcp.org/install.sh | bash`）。
  - 已知未修问题（截至 2026-11）：联合文献检索的 Europe PMC 常超过固定的 12 秒超时（issue #297，尚无 per-source 超时开关）；`search gwas --trait "type 2 diabetes"` 因只做精确标签匹配而返回空（issue #296）。
  - 各上游数据源有独立授权条款，部分限制商业或临床使用；输出不能替代临床判断。仓库根 README 顶部自己就写了这条 Data terms。

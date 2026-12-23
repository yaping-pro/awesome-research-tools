---
slug: "econagentskills"
name: "EconAgentSkills"
repo: "JonasWeinert/EconAgentSkills"
category: "domain"
category_label: "领域专用"
scenario_key: "econometric-design"
scenario: "我做经济学/政策实证（DID/IV/RDD）"
license: "CC0-1.0"
license_status: "declared"
install: "按 README 装入 skills 目录"
os: ["any"]
requires: ["R 或 Stata（部分 skill）"]
limits:
  - "2026-05 后停更"
  - "Python 生态对异质性稳健 DiD 支持弱，需切 R/Stata"
claims_checked: []
stars: 72
last_push: "2026-05-05"
status: "active"
verified_by: "steven"
verified_at: "2026-12-23"
related: {}
---

# EconAgentSkills

**处境**：我做经济学/政策实证（DID/IV/RDD）

## 交付什么

- **来源**：[`JonasWeinert/EconAgentSkills`](https://github.com/JonasWeinert/EconAgentSkills)（CC0 1.0）
- **简介**：面向**经济学实证研究**的 10 个 Agent Skills（data：`working-with-data`/`api-data-fetcher`/`stata-data-cleaning`；analysis：`python-panel-data`/`r-econometrics`/`stata-regression`；writing：`academic-paper-writer`/`latex-tables`；communication：`econ-visualization`/`beamer-presentation`），围绕 DIME 惯例与现代 DiD/IV/RDD 文献构建。`AGENT_POLICY.md` 里写死了「No silent estimator swaps」：交错处理时改用 Callaway–Sant'Anna 可以，但必须在脚本头注释与输出里交代，不许静默换估计量。`scripts/install_skills.py --target claude --all` 安装。
- **适合什么时候用**：
  - 经济学、金融、公共政策的政策评估类实证；需要「方法选型 + 可跑代码 + 成稿表格」一条链。
- **注意事项**：**2026-05 后未更新**，技能文本不会自己跟上最新计量文献；实际跑统计还需本机备好 R / Stata / Python 对应库。

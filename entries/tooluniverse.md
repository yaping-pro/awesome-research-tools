---
slug: "tooluniverse"
name: "ToolUniverse"
repo: "mims-harvard/ToolUniverse"
category: "domain"
category_label: "领域专用"
scenario_key: "biomedical-multi-tool"
scenario: "我要做生信/药理/药物发现的多步流程"
license: "Apache-2.0"
license_status: "declared"
install: "uv 安装并接入 MCP"
os: ["macOS", "Linux"]
requires: ["Python 3.10+", "uv"]
limits:
  - "2700+ 工具全量注入会爆上下文，用 Compact Mode"
  - "Apple Silicon 需 macOS ≥ 14"
claims_checked: []
stars: 1956
last_push: "2026-12-23"
status: "active"
verified_by: "steven"
verified_at: "2026-12-23"
related:
  biomcp: "轻量检索"
---

# ToolUniverse

**处境**：我要做生信/药理/药物发现的多步流程

## 交付什么

- **来源**：[`mims-harvard/ToolUniverse`](https://github.com/mims-harvard/ToolUniverse)（哈佛医学院 Zitnik Lab，Apache-2.0）
- **简介**：把 2700+ 科研工具（数据库 API、科学计算、ML 模型）统一成一套 AI Agent 可调用的平台，同时提供 **MCP Server**、官方 Agent Skills、Python SDK 与 `tu` CLI。覆盖 PubMed 等文献库检索、基因/靶点筛选、蛋白结构与分子相互作用、分子对接与虚拟筛选、ADMET 预测、肿瘤突变分析等；配套 `ToolUniverse` 论文已发表于 Nature Methods（2026-12-07）。关键点是为工具调用保留记录与出处，不让模型凭记忆编实验结果。
- **适合什么时候用**：
  - 生信 / 药理 / 计算生物学 / 早期药物研发：想把「疾病机制 → 靶点筛选 → 候选化合物 → 结合预测 → 安全性评估 → 证据汇总」交给 Agent 串起来跑。
  - 已经在用 Claude Code / Codex / Cursor / Gemini CLI，想用一条命令把 MCP + Skills 装齐（`npx skills add mims-harvard/ToolUniverse`，或 `claude plugin install tooluniverse@tooluniverse`）。
- **谨慎 / 注意事项**：
  - **上下文开销**：2700+ 工具全量暴露会吃掉上下文，官方给了 Compact Mode（压缩成 4–5 个发现工具，省约 99% 窗口）。
  - **依赖门槛**：需 Python ≥ 3.10；Apple Silicon 需 macOS ≥ 14（`faiss-cpu` 无更早 arm64 wheel）；官方明确要求用 `uv` 而非系统 `pip`（PEP 668）。本地 ML/化学信息学/绘图工具要另装 extras，`tooluniverse-doctor` 可查缺。
  - 部分工具有速率限制或需 API Key，装完先跑一遍验证再写进流水线。
  - **和 `biomcp` 的分工**：只是查文献/变异/通路/药物/临床试验，用 `biomcp`（单二进制、无 Python 依赖、更快）；要接分子对接、ADMET、ML 模型这类重工具才上 ToolUniverse。

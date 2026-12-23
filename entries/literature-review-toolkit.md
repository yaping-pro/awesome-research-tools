---
slug: "literature-review-toolkit"
name: "Literature Review Toolkit"
repo: "gallantlab/literature-review-toolkit"
category: "literature"
category_label: "文献与调研"
scenario_key: "systematic-review-audit"
scenario: "我要**能交出去的文献总表**，每条引用都得查得到"
license: "MIT"
license_status: "declared"
install: "按 README 配 LITREVIEW_EMAIL / OPENALEX / S2 key 后运行"
os: ["any"]
requires: ["Python 3", "xlsxwriter", "python-docx"]
limits:
  - "1,158 篇仅检索跑道约 1.5 小时"
  - "无 DOI 文献仍需人工复核"
claims_checked: []
stars: 25
last_push: "2026-12-20"
status: "active"
verified_by: "steven"
verified_at: "2026-12-23"
related:
  hyperresearch: "快报告"
  citation-snowball: "单篇种子扩展"
---

# literature-review-toolkit

**处境**：我要**能交出去的文献总表**，每条引用都得查得到

## 交付什么

- **来源**：[`gallantlab/literature-review-toolkit`](https://github.com/gallantlab/literature-review-toolkit)（Gallant Lab，MIT，v2.10.0）
- **简介**：把「AI 写综述」拆成**agent 判断 + 确定性脚本核验**两半的文献综述工具包。两种模式：**topic**（从问题向外检索）与 **lab**（从一个实验室的出版物倒推研究主题并定位领域）。流水线 8 步：并行检索跑道 + 强制的 **antecedents** 跑道补领域源头 → 每条引用对接 **PubMed / PMC / CrossRef / DataCite / arXiv** 验真 → 由已验证 DOI 规范成 **APA-7**（无 DOI 转人工）→ OpenAlex 引文数并与 Semantic Scholar 对照、每条摘要与原文摘要比对 → 用参考文献表与施引文献**挖回检索漏掉的论文** → 可选交互式 lineage 时间线 → 通过完整审计才生成带注释的 `.xlsx`，否则拒绝出表。
- **适合什么时候用**：
  - 开题、跨方向补课、系统梳理文献脉络，且**不想事后逐条查假引用**。
  - 需要一份可交付的文献总表（`.xlsx`）+ 理论脉络时间线。
- **注意事项**：
  - **不是快餐**：官方实测一次 1,158 篇的构建，仅检索跑道就约 **1.5 小时**；按小时规划，不是分钟。
  - 文档里那句「不加核验时搜索 agent 约 **1/4** 引用出错」是他们做这套工具的动因，也是这套工具唯一真正的卖点——**核验在代码里，不靠模型自律**。
  - 需要 Python 3 + `xlsxwriter`/`python-docx`，并配 `LITREVIEW_EMAIL`（NCBI/CrossRef 强制要联系邮箱）、`OPENALEX_API_KEY`、`S2_API_KEY`（免费申请；不配就共享 IP 配额，校园网常常已被耗光）。可选装 `poppler`（PDF）与 `rsvg-convert`（时间线导出）。
  - **24 star 的小众项目**，但背后是 Gallant Lab 在维护，版本号已到 2.10.0、有完整文档站；无 DOI 的文献仍需人工复核。
  - 与 `hyperresearch` 的分工：要**带引用的报告/新问题调研**用 hyperresearch；要**可审计的综述文献库**用本工具。与 `paperdoctor` 的分工：paperdoctor 核「一篇论文与它的代码」，本工具核「一个领域的引文网络」。

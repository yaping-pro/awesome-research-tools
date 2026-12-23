---
slug: "hyperresearch"
name: "Hyperresearch"
repo: "jordan-gibbs/hyperresearch"
category: "literature"
category_label: "文献与调研"
scenario_key: "deep-research-report"
scenario: "我要**写综述/摸底报告**，越快越好"
license: "MIT"
license_status: "declared"
install: "pip install hyperresearch 或按 README 装 skill"
os: ["any"]
requires: ["Python 3", "模型 API"]
limits:
  - "DRACO 榜首与 250+ 来源属作者自报，样本仅 10 题"
claims_checked: []
stars: 5452
last_push: "2026-12-08"
status: "active"
verified_by: "steven"
verified_at: "2026-12-23"
related:
  literature-review-toolkit: "可审计文献表"
---

# hyperresearch

**处境**：我要**写综述/摸底报告**，越快越好

## 交付什么

- **来源**：[`jordan-gibbs/hyperresearch`](https://github.com/jordan-gibbs/hyperresearch)（MIT，PyPI `hyperresearch`）
- **简介**：面向 Claude Code / OpenAI Codex 的**深度调研 harness**：一条 prompt 进入「分题 → 多路并发检索 → 引用核验 → 写作」的 16 步 tier 自适应流水线，产出带来源溯源的报告。检索端一次覆盖 OpenAlex、Crossref、CORE、DOAB、ClinicalTrials.gov、SEC EDGAR、FRED 等，按 DOI/标题去重；所有读过的材料落入 markdown + SQLite 的**可检索 vault**，下次会话先复用再抓取。
- **机制亮点**：
  - **引用先去伪**：ship gate 前有专门的 cite-checker 逐句核对「这条引用是否真的支持这句话」，虚构引文与未标注的撤稿属于硬阻断；同一新闻稿的多次转载按「一个来源」计权（独立性审计）。
  - **只许局部修补**：4 个 Critic 并行挑刺，修补器被工具锁定，只能外科手术式改句，不能推倒重写整份报告。
  - **付费墙不糊弄**：闭源论文不会退化成一个 1500 字符摘要冒充「已读」，而是经 Unpaywall / Europe PMC / CORE 找**合法**开放版本存全文，替换过程在笔记与 CLI 输出里明示。
  - **可续跑**：每次运行留 manifest，`run resume` 从断掉的步骤接着走。
- **适合什么时候用**：
  - 写文献综述前的跨库摸底、方法学对比、找「同类边界条件别人怎么处理」。
  - 从 30 分钟的快速问答到论文级长篇（dissertation 档为实验性，25K–80K 词、300–450 来源）。
- **谨慎 / 注意事项**：
  - DRACO 榜首 77.7 与「250+ 来源」均为**作者自报**，样本仅 10 题，别当独立评测结论。
  - 本仓库是 harness，仍要吃 Claude Code / Codex 的模型额度；托管版 hyperresearch.ai 是另一条付费路径。
  - `pip install hyperresearch` 后需 `hyperresearch install`（或走 plugin / `npx skills add`）把 skill 装进当前项目；Codex 端需 `workspace-write` 与联网授权。

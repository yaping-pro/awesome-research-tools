---
slug: "research-paper-lifecycle-skills"
name: "Research Paper Lifecycle Skills"
repo: "ShaishavMaisuria/research-paper-lifecycle-skills"
category: "submission"
category_label: "投稿与返修"
scenario_key: "submission-compliance"
scenario: "我要查**双盲匿名/CFP/BibTeX 真伪**，顺手写个 Rebuttal"
license: "Apache-2.0"
license_status: "declared"
install: "按 README 装入 skills 目录"
os: ["any"]
requires: ["Agent Skills 运行时"]
limits:
  - "42 个 skill 粒度高，需按阶段挑用"
  - "会议规则靠联网核对，离线时会退化"
claims_checked: []
stars: 131
last_push: "2026-10-24"
status: "active"
verified_by: "steven"
verified_at: "2026-12-23"
related:
  paper2rebuttal: "多轮返修工作台"
---

# research-paper-lifecycle-skills

**处境**：我要查**双盲匿名/CFP/BibTeX 真伪**，顺手写个 Rebuttal

## 交付什么

- **来源**：[`ShaishavMaisuria/research-paper-lifecycle-skills`](https://github.com/ShaishavMaisuria/research-paper-lifecycle-skills)（Apache-2.0 协议）
- **简介**：覆盖科研论文全生命周期的 **42 个 Agent Skills**，从文献检索与遗漏检查、DOI/BibTeX 真实性核验、LaTeX 排版、会议实时 CFP/投稿要求核对、**双盲匿名化检查**，到模拟审稿、**Rebuttal 撰写**、Artifact 复现检查以及汇报幻灯片/海报制作。
- **适合什么时候用**：
  - **投稿前合规把关**：特别是检查**双盲匿名泄露**、目标期刊/会议页数与格式限制、BibTeX 引用真伪（有专门核验脚本查真实元数据）。
  - **收到审稿意见后的 Rebuttal 阶段**：这是其它几个仓库较少覆盖的环节。
  - **非纯 AI/CV 学科**：设计上偏向跨学科通用（Field-agnostic）。
- **注意事项**：技能数量多（42 个），部分能力与 `zlab-*`、`P-Accept` 重叠，按需挑选对应阶段 Skill 调用即可；实时查文献元数据与 CFP 规则需联网。

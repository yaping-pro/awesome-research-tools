---
slug: "best-paper-writing-skill"
name: "Best Paper Writing Skill"
repo: "gulucaptain/Best-Paper-Writing-Skill"
category: "writing"
category_label: "动笔写作"
scenario_key: "first-draft-abstract-intro"
scenario: "思路和实验数据都有了，就差把它写成顶会英文"
license: "CC-BY-4.0"
license_status: "declared"
install: "复制 skills/bestpaper-writing 到 ~/.agents/skills（或按 install.sh）"
os: ["any"]
requires: ["Agent Skills 运行时"]
limits:
  - "只覆盖 Title/Abstract/Intro/Method/Experiments 与配图规划，不做 related work、rebuttal、proofreading"
  - "语料是 CV/AI/ML 顶会，其他学科风格不适用"
claims_checked:
  - claim: "60 篇获奖论文全部用于生成"
    verdict: "partial"
    evidence: "55 篇逐句标注 + 5 篇 2024 年留作测试，见 PAPER_LIST.md"
stars: 1962
last_push: "2026-11-26"
status: "active"
verified_by: "steven"
verified_at: "2026-12-23"
related:
  paperdraw: "结果图排版"
  cns-skills: "可编辑矢量主图"
---

# Best-Paper-Writing-Skill

**处境**：思路和实验数据都有了，就差把它写成顶会英文

## 交付什么

- **来源**：[`gulucaptain/Best-Paper-Writing-Skill`](https://github.com/gulucaptain/Best-Paper-Writing-Skill)（v1.2，**CC BY 4.0**，1.9k★）
- **简介**：对 **55 篇 CVPR/ICCV/NeurIPS 获奖论文逐句标注（2021–2025）**，另 5 篇（2024）留作测试，合计 60 篇，提炼成 Agent 可执行的写作 Skill。`SKILL.md` 的 corpus profile 归纳出获奖论文摘要/引言的五个共同点：**锐利的动机（点名前作 + 具体缺口）→ 关于问题的一个想法 → 清楚定位（最近工作在哪儿、一个可检验的差异）→ 有证据的自信主张（1–2 个头条数字）→ 朴素有节奏的措辞**（每句只讲一次、转折简短、不用破折号、避免 `, making …` 尾巴）。
- **核心特点**：
  - 覆盖 Title、Abstract、Introduction，以及 Method、Experiments 与**配图规划**：Step 5c 读 `references/figures.md`，产出 figure plan、Figure 1、方法总览与结果图——内容已知就画，缺结果处留 planned placeholder。
  - 由 claim map 延伸到 **evidence map**：claim → 方法小节 → 实验（表/图）→ 消融；找不到证据的主张在引言里降调，或补一个实验 `[TODO]`。
  - 自己带 `evals/` 评测与 `template/CVPR2027/` 模板，可直接写进 CVPR 作者包 LaTeX。
- **适合什么时候用**：
  - 已有实验结论与要点，准备从零起草 **CV/AI/ML 顶会 LaTeX 论文**。
  - 想把已经写得偏“AI 味”的英文草稿改写得更紧凑、像人类顶会作者的表达。
- **不适合 / 注意事项**：
  - 明确**不做** related-work 综述、rebuttal 或纯 proofreading——这三件事在本目录各有专仓（`literature-review-toolkit` / `Paper2Rebuttal` / `zlab-ai-paper-checking`）。
  - 图表规划能做，但本仓不是排版引擎：要把结果图排成精确毫米、可编辑 PPTX，仍配 `cns-skills` 或 `Scientific-Figure-Design`。

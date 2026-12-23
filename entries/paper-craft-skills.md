---
slug: "paper-craft-skills"
name: "Paper Craft Skills"
repo: "zsyggg/paper-craft-skills"
category: "presentation"
category_label: "汇报与海报"
scenario_key: "talk-from-paper"
scenario: "组会/答辩要讲一篇论文，要**好看"
license: "无 LICENSE（默认保留所有权利）"
license_status: "missing"
license_note: "仓库无 LICENSE 文件且 2026-05 后停更；本地自用可以，fork/再分发需联系作者。"
install: "npx skills add zsyggg/paper-craft-skills"
os: ["any"]
requires: ["Node.js", "生图模型额度"]
limits:
  - "幻灯片整页是图片，导出后改不了文字与数值"
  - "2026-05 后停更，无 LICENSE 不可再分发"
claims_checked: []
stars: 1900
last_push: "2026-05-29"
status: "active"
verified_by: "steven"
verified_at: "2026-12-23"
related:
  research-poster-skill: "可编辑 pptx"
---

# paper-craft-skills

**处境**：组会/答辩要讲一篇论文，要**好看

## 交付什么

- **来源**：[`zsyggg/paper-craft-skills`](https://github.com/zsyggg/paper-craft-skills)（**无 LICENSE 文件**）
- **简介**：三个面向「把论文讲清楚」的 skill，装完即用（`npx skills add zsyggg/paper-craft-skills`，无需 API key 就能装）：
  - **`paper-deck`**：先做叙事结构 + 逐页视觉导演，再**为每页写生图提示词、生成 16:9 整页图**，最后合成 `.pptx` + `.pdf`。四种风格预设：`journal-minimal`（Nature/IEEE 风，答辩/组会首选）、`business-research`、`warm-notes`、`liquid-glass`。PDF 里有强图时会规划哪几页用**真实图**、怎么裁切装框，而不是全部瞎编。
  - **`paper-analyzer`**：读全文 → 搜 GitHub 上的开源实现 → 把代码与论文对照 → 出带公式、Mermaid 图的深度 HTML 长文，三种写作风格。
  - **`paper-comic`**：方法图解，先给方案（封面/概述/机制细节），**必须用户确认范围、张数、语言、风格**后才画，支持 `paper-figure`（出版级示意）与 `sketchnote`（手绘笔记风）。
- **适合什么时候用**：
  - 组会/答辩要把一篇论文讲明白，且接受**整页生图**的观感（比 PowerPoint 硬排版好看得多）。
  - 想把论文转成可分享的网页长文或方法示意图。
- **注意事项**：
  - **幻灯片是整页图片**，导出后在 PPT 里**不能改文字和数值**——这点与 `research-poster-skill`（原生可编辑对象）正好相反，按「要不要事后改」二选一。
  - **仓库无 LICENSE**（默认保留所有权利），且最后一次提交停在 2026-05-29；本地用无碍，fork/再分发需自行联系作者。
  - `paper-deck` 的质量取决于生图模型额度与提示词，`--slides 12` 这类参数要按篇幅给；纯文字稿也能跑，但真图复用效果更好。

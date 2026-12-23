---
slug: "snap-skills"
name: "Snap Skills（create-presentation）"
repo: "snap-stanford/snap-skills"
category: "presentation"
category_label: "汇报与海报"
scenario_key: "slide-deck-web"
scenario: "我要网页版演示（Markdown 写、带演讲备注）"
license: "无 LICENSE（默认保留所有权利）"
license_status: "missing"
license_note: "仓库无 LICENSE 文件，默认保留所有权利；本地自用可以，不能再分发。"
install: "npx skills add snap-stanford/snap-skills --skill create-presentation"
os: ["any"]
requires: ["Node.js"]
limits:
  - "产出 Slidev 网页演示，不生成 .pptx/Keynote"
claims_checked: []
stars: 103
last_push: "2026-07-30"
status: "active"
verified_by: "steven"
verified_at: "2026-12-23"
related:
  paper-craft-skills: "生图 PPTX"
---

# snap-skills

**处境**：我要网页版演示（Markdown 写、带演讲备注）

## 交付什么

- **来源**：[`snap-stanford/snap-skills`](https://github.com/snap-stanford/snap-skills)（斯坦福大学 SNAP 研究团队）
- **简介**：斯坦福 SNAP 实验室开源的 Agent Skills 集合，包含 `create-presentation`（基于 Slidev 生成科研汇报幻灯片）、`paper-writing`（Overleaf 论文协作）等技能。
- **适合什么时候用**：
  - **组会汇报、学术会议 Talk、开题/答辩准备**：已有论文大纲或 Markdown 笔记，想用 **Slidev**（Markdown + Vue）快速生成带分步动画和演讲者备注、且可用 Git 版本管理的演示文稿。
- **不适合 / 注意事项**：`create-presentation` 明确**只生成 Slidev（网页/PDF 演示），不生成 `.pptx` / Keynote**；需要本地 Node.js（≥ 18）和 npm。若导师或会议强制要求提交可编辑的 `.pptx`，请勿使用此工具。

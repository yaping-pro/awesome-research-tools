---
slug: "research-poster-skill"
name: "Research Poster Skill"
repo: "adam-j-ali/research-poster-skill"
category: "presentation"
category_label: "汇报与海报"
scenario_key: "conference-poster"
scenario: "我要做**学术会议海报**，之后还得自己改数字"
license: "MIT"
license_status: "declared"
install: "复制 skills/research-poster 到 skills 目录"
os: ["any"]
requires: ["Python 3", "python-pptx/matplotlib", "LibreOffice 或 PowerPoint"]
limits:
  - "0★ 新仓，先跑自带示例验证渲染链"
  - "渲染 PDF/PNG 需 LibreOffice 或 PowerPoint"
claims_checked: []
stars: 0
last_push: "2026-12-07"
status: "active"
verified_by: "steven"
verified_at: "2026-12-23"
related:
  paper-craft-skills: "整页生图 PPT"
---

# research-poster-skill

**处境**：我要做**学术会议海报**，之后还得自己改数字

## 交付什么

- **来源**：[`adam-j-ali/research-poster-skill`](https://github.com/adam-j-ali/research-poster-skill)（MIT；**注意**：推文里写的 `adamjali/research-poster-skill` 是 404，正确用户名带连字符）
- **简介**：把 PDF 摘要做成**投稿级学术海报**的 Claude Code Skill：输出可编辑 `.pptx` + PDF + 预览 PNG，图表默认是 **PowerPoint 原生图表**（避开 PowerPoint 的“图表需修复”提示），文字/分区带/数字块全部可改。SKILL.md 是 6 阶段流水线（数据核对 → 会议规则与引用核验 → 版式 → 造图 → 渲染 QA → 交付），带 6 份强制 reference（`data-integrity`、`venues`、`design-rules`、`build-and-charts`、`rendering-qa`、`citations`）；给一张旧海报还能抽取 house style 套到新内容上。
- **适合什么时候用**：
  - 会议前把摘要扩成 ePoster（RSNA/AHA/ASH/ASCO 等），且**后续还要自己改数字**——位图海报做不到这点。
  - 手上有旧海报，想换内容沿用同一视觉规范。
- **注意事项**：
  - **0 star、2026-12 才建的新仓库**，不要当成熟工具用；先跑 `skills/research-poster/references/examples/build_poster_example.py` 验证渲染链再喂真摘要。
  - 依赖 Python 3 + `python-pptx`/`matplotlib`/`pdfplumber`/`pymupdf` 等，且渲染 PDF/PNG 需 **LibreOffice 或 macOS 上的 Microsoft PowerPoint**，缺一个就只能拿到 pptx。
  - 数据一致性靠 skill 内的核对流程，不靠模型自律；投稿前仍应人工比对摘要原始数值。

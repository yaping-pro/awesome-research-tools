---
slug: "cns-skills"
name: "CNS Skills"
repo: "daydayup-xq/cns-skills"
category: "figures"
category_label: "画图"
scenario_key: "cns-figure-engineering"
scenario: "我要一张**能投稿、还能改字**的机制图/主图"
license: "PolyForm-Noncommercial-1.0.0"
license_status: "restricted"
license_note: "PolyForm Noncommercial 1.0.0：学术/个人可用，商用不行；字体资产 AGPL-3.0 带嵌入例外。"
install: "按 README 装入 skills 目录；PPTX 导出需浏览器内核"
os: ["any"]
requires: ["Python 3.9+", "pymupdf/headless Chrome/python-pptx（可选）"]
limits:
  - "非商业许可，商用不行"
  - "v2.5.0-beta"
  - "「26 组跨 4 模型实测」为作者自报"
claims_checked:
  - claim: "26 组跨 4 个前沿模型实测"
    verdict: "unverified"
    evidence: "作者自报，无第三方复现"
stars: 146
last_push: "2026-12-21"
status: "active"
verified_by: "steven"
verified_at: "2026-12-23"
related:
  paperdraw: "多版并行挑稿"
---

# cns-skills

**处境**：我要一张**能投稿、还能改字**的机制图/主图

## 交付什么

- **来源**：[`daydayup-xq/cns-skills`](https://github.com/daydayup-xq/cns-skills)（**PolyForm Noncommercial 1.0.0**，字体资产 AGPL-3.0 带嵌入例外；125★，2026-12-21 仍在更新）
- **简介**：面向 **Cell / Nature / Science 及子刊、顶会**的 4 件套（`cns-figure` / `cns-writing` / `cns-research` / `cns-evolve`）。核心是 `cns-figure-skill` v2.5.0-beta，它把画图分成**互不混用的两条渲染路径**：**Mode 1** 概念图（Fig.1 总览、机制、架构、Graphical Abstract）用 HTML/CSS + 内联 SVG 排版，导出矢量 PDF/SVG/PNG，按需转**可编辑 PPTX**；**Mode 2** 数据图（Fig.2–N、Extended Data）用**精确毫米**的 Matplotlib 排版并绑定 Source_Data 溯源。另有 Mode 0 先把实验证据四桶分诊成 `STORY_OUTLINE.md`。色板先锁定再用（22 套预设 + 按学科/自然色推断），探索阶段才许出 2–3 个变体让你挑。
- **适合什么时候用**：
  - 要交**投稿级主图**，且要求「以后还能改字、挪箭头」——这是它相对生图路线的唯一硬优势。
  - 图和数据要严格分离：Mode 2 里每个刻度都必须指向真实数据或稿件数字。
- **注意事项**：
  - **非商业许可**：PolyForm Noncommercial 1.0.0——学术/个人可用，**商业用途不行**；字体资产另走 AGPL-3.0。放进本合集是记录，不代表可再分发用于产品。
  - 仍是 **v2.5.0-beta**；作者帖子里「26 组跨 4 个模型实测」属**自报**，没有第三方复现。
  - 依赖 Python 3.9+（matplotlib/numpy/pillow，可选 pymupdf、headless Chrome、python-pptx）；Mode 1 的 PPTX 导出要浏览器内核。
  - 与 `PaperDraw` 的分工：PaperDraw 让**多个模型各画一版**供你挑；cns-skills 是**一套确定性代码**把版式和色板锁死，追求可复现而非多样。

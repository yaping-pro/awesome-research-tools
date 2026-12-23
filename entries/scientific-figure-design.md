---
slug: "scientific-figure-design"
name: "Scientific Figure Design"
repo: "qhy991/Scientific-Figure-Design"
category: "figures"
category_label: "画图"
scenario_key: "drawio-schematics"
scenario: "我要论文里的**方法框图**，而且事后还得能用 Draw.io 改"
license: "other (见 LICENSE)"
license_status: "declared"
install: "按 README 安装 skill 与 drawio 导出依赖"
os: ["any"]
requires: ["draw.io / diagrams.net", "Python 3"]
limits:
  - "只管框图/流程图，统计数据图不归它"
claims_checked: []
stars: 68
last_push: "2026-12-18"
status: "active"
verified_by: "steven"
verified_at: "2026-12-23"
related:
  paperdraw: "统计图"
---

# Scientific-Figure-Design

**处境**：我要论文里的**方法框图**，而且事后还得能用 Draw.io 改

## 交付什么

- **来源**：[`qhy991/Scientific-Figure-Design`](https://github.com/qhy991/Scientific-Figure-Design)
- **简介**：面向科研论文的确定性绘图 Skill 与 Python 工具链（核心仅需 Python 3.10+ 标准库）。先生成结构化图谱与可编辑的 **`.drawio` 源文件**，再校验单双栏宽度、字号、线宽和全论文统一配色，并导出 SVG、PDF 和 300 DPI PNG。内置 581 个 SVG 矢量图标及 arXiv 插图风格分析脚本。
- **适合什么时候用**：
  - 需要绘制**方法框架图、技术路线图、系统流程图、原理示意图**，且希望后续能用 Draw.io 直接拖拽微调细节（而不是让生图模型生成无法修改的位图）。
- **不适合 / 注意事项**：
  - 不适合折线图、柱状图、热力图等**统计数据图**（这类仍用 `matplotlib` / `seaborn`）。
  - 命令行导出 SVG/PDF/PNG 需本机安装 Draw.io Desktop CLI（仅编辑 `.drawio` 则不需要）。

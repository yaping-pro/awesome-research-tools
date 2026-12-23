---
slug: "diagram-design"
name: "Diagram Design"
repo: "cathrynlavery/diagram-design"
category: "figures"
category_label: "画图"
scenario_key: "general-diagrams"
scenario: "我要汇报/网页/博客里的**漂亮矢量图"
license: "MIT"
license_status: "declared"
install: "按 README 作为 skill 装入"
os: ["any"]
requires: ["Agent Skills 运行时"]
limits:
  - "面向演示/文档版式，不是期刊栏宽规范"
claims_checked: []
stars: "83720"
last_push: "2026-12-22"
status: "active"
verified_by: "steven"
verified_at: "2026-12-23"
related:
  scientific-figure-design: "投稿框图"
---

# diagram-design

**处境**：我要汇报/网页/博客里的**漂亮矢量图

## 交付什么

- **来源**：[`cathrynlavery/diagram-design`](https://github.com/cathrynlavery/diagram-design)（MIT 协议）
- **简介**：高颜值编辑级图表设计 Skill，支持 **54 种图表类型**，直接输出**单文件自包含 HTML + SVG**（拒绝廉价阴影与默认 Mermaid 粗糙感），支持从 Draw.io / Mermaid / Excalidraw / PlantUML 导入重绘，也支持导出 PNG / SVG 及按指定网站配色定制风格。
- **适合什么时候用**：
  - **科研汇报、技术文档、Slidev 网页 PPT 或项目主页配图**：想快速得到干净现代的 SVG/HTML 架构图、时序图、象限图等。
  - **与 `Scientific-Figure-Design` 的分工**：需要严格满足**论文双栏/单栏印刷规范（85mm/178mm、8–9pt 字号）及 `.drawio` 源文件精修**时选 `Scientific-Figure-Design`；需要快速出高质量矢量图用于展示、网页、汇报或后期再转导出时选 `diagram-design`。

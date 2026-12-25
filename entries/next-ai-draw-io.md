---
slug: "next-ai-draw-io"
name: "Next AI Draw.io"
repo: "DayuanJiang/next-ai-draw-io"
category: "figures"
category_label: "画图"
scenario_key: "conversational-diagram-editing"
scenario: "我有现成的 Draw.io 图、草图或架构源文件，想用对话让 AI **修改/重画，同时保留每个图形对象可编辑、可撤销**"
license: "Apache-2.0"
license_status: "declared"
install: "桌面版直接安装；Claude Code 可 `claude mcp add --scope user drawio -- npx @next-ai-drawio/mcp-server@latest`；其他支持 MCP 的客户端见官方安装页"
os: ["macOS", "Windows", "Linux"]
requires: ["Node.js（MCP 方式）或官方桌面应用", "支持的 LLM provider 与 API key；可配置 Ollama 本地模型"]
limits:
  - "通过模型生成/修改时，当前画布、上传的图像/PDF或源文件内容会作为上下文交给所配置的模型服务；API key 保存在浏览器不等于素材不离开设备，敏感图稿避免用公用在线 Demo"
  - "输出是可编辑 Draw.io/XML 图形，不保证对截图/手绘进行像素级复刻；连线逻辑、节点关系和生成的代码架构图仍要人工核对"
  - "在线 Demo 有使用额度限制；自带 key 可解除额度限制，但模型 API 仍可能收费"
  - "不同模型输出的布局与图标遵循程度有差异；官方 Gallery 的样例展示能力，不等于对任意复杂图的质量保证"
claims_checked:
  - claim: "可从文字、截图、手绘、PDF、Markdown 或代码生成/修改 Draw.io 图"
    verdict: "true"
    evidence: "README Features：sentence-to-diagram；支持 screenshot/sketch redraw、上传 PDF/Markdown/code 生成图；MCP 可读 Terraform/CDK/CloudFormation 并绘制"
  - claim: "图形对象保持可编辑，并可比较、撤销或恢复 AI 修改"
    verdict: "true"
    evidence: "README：输出是 normal draw.io diagram，可逐个移动/改名/改样式；每次 AI 改动形成 version，可 compare/restore/undo，支持 .drawio/.png/.svg 导出"
  - claim: "支持 MCP 与桌面端"
    verdict: "true"
    evidence: "README 为 Claude Code、Cursor、VS Code 等提供 MCP 安装；另有 Windows/macOS/Linux 桌面版 releases"
  - claim: "自带 key 的情况下素材绝不发送到任何服务端"
    verdict: "partial"
    evidence: "README 只承诺 key 留在浏览器、不发送服务器保存；图像/画布仍需发给配置的模型服务处理。自托管或本地模型可降低外传面，但须按实际配置核验"
stars: 37708
last_push: "2026-12-25"
status: "active"
verified_by: "steven"
verified_at: "2026-12-25"
related:
  cell-su7: "要把位图高保真反推成可编辑 PPT/AI，用它；要对话式生成/修改原生 Draw.io 图，用 Next AI Draw.io"
  scientific-figure-design: "需要论文技术图的设计规范与手工可编辑 draw.io 源文件，用它；想在真实 Draw.io 画布里让 AI 交互改图，用 Next AI Draw.io"
  paperbanana: "从论文段落批量生成方法图候选，用它；已有图或源文件要对话式修改并保留对象，用 Next AI Draw.io"
---

# Next AI Draw.io

**处境**：我有现成的 Draw.io 图、草图或架构源文件，想用对话让 AI **修改/重画，同时保留每个图形对象可编辑、可撤销**

## 交付什么

- **来源**：[`DayuanJiang/next-ai-draw-io`](https://github.com/DayuanJiang/next-ai-draw-io)（Apache-2.0，37,708★，2025-03 建仓，2026-12-25 仍在更新）。提供 Web、macOS/Windows/Linux 桌面版，以及 MCP Server。
- **输入**：自然语言描述、截图/手绘草稿、PDF、Markdown、代码；MCP 还可读取 Terraform、CDK、CloudFormation 源文件生成架构图。
- **输出**：真实的 Draw.io 画布与可编辑对象，不是整页扁平 PNG；支持 `.drawio`、SVG、PNG 导出。AI 每次修改记为版本，可比较、撤销或恢复。支持通过 MCP 接入 Claude Code、Cursor、VS Code 等 Agent。
- **适合什么时候用**：已有技术路线图或架构图，导师/同事要求改结构、翻译标签、调整模块；或从代码基础设施定义生成可继续人工整理的架构图。
- **注意事项**：
  - **不是截图的像素级复刻器**。它会根据图片/PDF重构为图形对象，复杂结构、箭头方向与模块关系仍要和来源对照确认。
  - **数据路径看你选的模型**：自己的 API key 留在浏览器，不代表论文图、源代码、PDF 不会被发送给模型供应商。敏感材料优先自托管并使用本地 Ollama；别把 API key 与数据隐私混为一谈。
  - 在线版有用量限制；换成自带 API key 后，费用按所选模型供应商计算。支持 Ollama 也不等于所有模型都能达到同样的图表质量。
  - 和 `cell_su7` 分工不同：`cell_su7` 追求把既有位图高保真还原成 PPT/AI；Next AI Draw.io 擅长在 Draw.io 里交互生成、改结构与版本回滚。

---
slug: "paperdraw"
name: "PaperDraw"
repo: "xzx34/PaperDraw"
category: "figures"
category_label: "画图"
scenario_key: "statistical-figures"
scenario: "我要**统计图/实验表**，还想以后改数字"
license: "Apache-2.0"
license_status: "declared"
install: "按 README 安装并把图像命令写回 LaTeX"
os: ["any"]
requires: ["Python >= 3.10", "LaTeX"]
limits:
  - "生成的是图片与重建命令，需要 LaTeX 才能装配"
claims_checked: []
stars: 1115
last_push: "2026-12-23"
status: "active"
verified_by: "steven"
verified_at: "2026-12-23"
related:
  cns-skills: "毫米级排版"
---

# PaperDraw

**处境**：我要**统计图/实验表**，还想以后改数字

## 交付什么

- **来源**：[`xzx34/PaperDraw`](https://github.com/xzx34/PaperDraw)（Apache-2.0）
- **简介**：面向论文排版成品的绘图 harness：覆盖 Figure 1、实验图、实验表与附录，由 Claude Code / Codex 等 agent 操作。核心是**多模型并行出初版**，作者挑一张后进入精修、校对，最后连同标题与重建命令插进 LaTeX。主对话只负责统筹与传达意见，规划/绘制/校对/安装各由独立调用完成，避免上下文被图淹掉。
- **适合什么时候用**：
  - 写 Figure 1 总览图、实验对比图这类需要反复改的图，想要多个初版并排挑。
  - 补齐 `Scientific-Figure-Design`（框图）与 `diagram-design`（HTML/SVG）**不覆盖**的**统计数据图/表格**。
- **注意事项**：审美判断仍归作者，agent 只负责产量与精修；交付依赖 LaTeX 源码，纯 Word 流程不适用。要求 Python ≥ 3.10。

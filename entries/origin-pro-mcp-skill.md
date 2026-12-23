---
slug: "origin-pro-mcp-skill"
name: "Origin Pro MCP"
repo: "leima-max/origin-pro-mcp-skill"
category: "domain"
category_label: "领域专用"
scenario_key: "originpro-automation"
scenario: "我要让 AI **直接操作 OriginPro** 出图（Windows）"
license: "MIT"
license_status: "declared"
install: "pip install -e . 后按 README 配 MCP server"
os: ["Windows"]
requires: ["OriginPro 2020+（商业授权）", "Windows Python 3.10+", "pywin32"]
limits:
  - "Windows 独占，需正版 OriginPro"
  - "2026-05-27 后停止更新"
  - "CI 在未装 Origin 时 skip，绿灯不代表本机能跑"
claims_checked:
  - claim: "23 个专业工具"
    verdict: "true"
    evidence: "本地统计 @mcp.tool：project 4 + worksheet 5 + graph 5 + style 5 + fitting 2 + labtalk 2"
stars: 256
last_push: "2026-05-27"
status: "active"
verified_by: "steven"
verified_at: "2026-12-23"
related:
  paperdraw: "生成图片"
  fiji-skill: "驱动本机专业软件"
---

# origin-pro-mcp-skill

**处境**：我要让 AI **直接操作 OriginPro** 出图（Windows）

## 交付什么

- **来源**：[`leima-max/origin-pro-mcp-skill`](https://github.com/leima-max/origin-pro-mcp-skill)（MIT，245★，v0.2.0，2026-05-15 建仓、2026-05-27 后停止更新）
- **简介**：把 **OriginPro 封装成 MCP server + skill** 的包，通过 Windows **COM（`Origin.ApplicationSI`）** 操作真实 Origin 本体，而不是用 Python 模仿 Origin 的绘图外观。本地数出**正好 23 个 `@mcp.tool`**，分布在 6 个模块：`project`（4）、`worksheet`（5）、`graph`（5）、`style`（5）、`fitting`（2）、`labtalk`（2）。两个设计细节值得夸：导出图后**用文件系统验证目标文件真实存在**（`expGraph`），CSV 导入会遵循你指定的工作簿名、避开 `impasc` 的副作用；`skills/publication-figure.md` 给了一套 SCI 排版流程。
- **适合什么时候用**：
  - 你的组里本来就用 Origin 出图，需要批量套模板、统一字体/坐标轴/图例，且要求**产出的 `.opju` 事后还能在 Origin 里手动改**。
  - 实验数据刚出来，想按固定排版批量出多组对比图。
- **注意事项**：
  - **Windows 独占**：需要 OriginPro 2020+（**商业授权软件**，不免费）、Windows 版 Python 3.10+（不能用 WSL 里的 Python）；macOS 用户得备 Windows 机或虚拟机。仓库自称 “sanitized”，不含原作者的私有配置。
  - 只覆盖 Origin 能做的事；曲线拟合结果、坐标刻度等仍建议回到 Origin 界面核一遍再投稿。
  - 测试带 “Origin 未安装则 skip” 的 pytest 逻辑，所以 CI 绿灯**不代表**在你机器上能跑通——第一次务必用 `examples/demo_iv.csv` 走一遍。
  - 与 `PaperDraw`（多模型并行画图）、`cns-skills`（代码排矢量图）的分工：那两个生成图片；这个**驱动宿主机上已有的专业软件**，产出物可继续编辑。

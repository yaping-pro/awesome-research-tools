---
slug: "academic-figure-skill"
name: "Academic Figure Skill"
repo: "TingxiYu/academic-figure-skill"
category: "figures"
category_label: "画图"
scenario_key: "journal-style-stat-figures"
scenario: "我要的统计图得**像 Nature/Cell/Science 的图**：字号、栏宽、矢量导出、色盲友好都对，还想出图前被审稿人视角挑一遍毛病"
license: "Apache-2.0"
license_status: "declared"
install: "克隆仓库后把整个目录（SKILL.md + references/ scripts/ assets/ install/）复制到 ~/.claude/skills/ 或 ~/.codex/skills/；不要只复制 SKILL.md"
os: ["any"]
requires: ["Python 或 R 运行时及绘图库（matplotlib/seaborn 或 ggplot2）", "中文字体（要中文标注时自备）", "Claude Code / Codex / Cursor 之一"]
limits:
  - "它是 Skill 包 + 生产脚本，需要本机有 Python 或 R 运行环境；脚本依赖缺失时先补齐，首次跑要自己处理环境"
  - "产物是可编辑的**代码（.py/.R）+ 矢量 PDF/SVG + 300dpi 预览**；不是 PPT/Illustrator 里能拖拽的图形对象，要拖图改走 cell_su7 或 next-ai-draw-io"
  - "2026-07-12 后未再更新（5 个多月）；29 种图型是静态清单，新图型需自己扩展"
  - "图鉴示例基于作者私有数据生成，只作风格参考；没有匹配脚本时会继承视觉参数重构，图型与数据适配仍需人工核验"
  - "中文标注需自备字体并确认 matplotlib/R 字体配置，否则易出方框"
claims_checked:
  - claim: "内置 29 种高频科研图型，火山图、PCA、小提琴图都有"
    verdict: "true"
    evidence: "README 图型表列 29 项；assets/figures/ 下每种均有配套 plot_*.py 与 plot_*.R 及预览 PNG"
  - claim: "四轮 QA、30 多项检查，另有审稿人模拟模式"
    verdict: "true"
    evidence: "README：Pass 0 反模式扫描 → Pass 1 代码级合规 → Pass 2 视觉逻辑与数据完整性 → Pass 3 渲染输出验证，共 30+ 项；另有“审稿人模拟模式”从五个维度给 must-fix / suggestion"
  - claim: "配 Nature / Science 专属色系、色盲友好，禁用廉价默认模板"
    verdict: "true"
    evidence: "SKILL.md Design Principles 明确禁用 matplotlib tab10 / ggplot hue_pal / Excel 默认色；README 给出 Nature 偏冷蓝、Cell 偏暖、Science 偏保守灰，色盲友好避免红绿独对"
  - claim: "输出的图可直接进行编辑"
    verdict: "partial"
    evidence: "交付为矢量 PDF/SVG + 生成脚本 + 统计/QA 报告，改版靠改脚本重跑；不是 PowerPoint/Illustrator 原生可拖拽对象"
stars: 863
last_push: "2026-07-12"
status: "active"
verified_by: "steven"
verified_at: "2026-12-26"
related:
  paperdraw: "要统计图且在 LaTeX 里改数字，用它；要 29 类图型 + 顶刊规范 + 四轮 QA 的成图流程，用 Academic Figure Skill"
  cns-skills: "要多面板投稿主图的毫米级排版与可编辑 PPTX，用它；这里强在统计图型覆盖与自动化质检"
  scientific-figure-design: "要方法框图且在 Draw.io 里手改，用它；这里是数据统计图与期刊版式合规"
  topconf-figure-gallery: "只想先看同类顶会主图长什么样，用它；要按期刊规范把数据画出来，用 Academic Figure Skill"
---

# Academic Figure Skill

**处境**：我要的统计图得**像 Nature/Cell/Science 的图**：字号、栏宽、矢量导出、色盲友好都对，还想出图前被审稿人视角挑一遍毛病

## 交付什么

- **来源**：[`TingxiYu/academic-figure-skill`](https://github.com/TingxiYu/academic-figure-skill)（Apache-2.0，863★，2026-07 建仓、2026-07-12 最后更新）。注意同名仓库 `jinhuili-lab/academic-figure-skill` 是 fork，原仓是 `TingxiYu`。
- **29 种图型**：热图、火山图、箱线图、PCA、RDA、雷达、桑基、AUROC、山脊、小提琴、边际密度、核密度、Mantel 相关、UpSet、森林图、混淆矩阵、流形、堆叠柱散点、配对箱线、标记基因点图、趋势线、3D/频率/密度热图、相关矩阵等；每种都带 `.py` 与 `.R` 两种生产脚本。
- **8 步闭环**：解析意图 → 分类图型原型 → 论证面板方案并让你确认 → 探测 Python/R 运行时 → 注入统一排版与配色 → 检索资产脚本 → 数据校验 → 四轮 QA。交付矢量 PDF 主图 + 300dpi PNG 预览 + 统计报告 + QA 报告。
- **四轮 QA（30+ 项）**：反模式扫描 → 代码级合规（字号、尺寸、导出参数、配色）→ 视觉逻辑与数据完整性 → 渲染输出验证；另有审稿人模拟模式，按科学清晰度、视觉层次、配色可访问性、排版可读性、完成度给 must-fix / suggestion。
- **适合什么时候用**：数据已跑完，要按目标期刊规范出一张能投的统计图；或者已有图总被说“像 AI 画的/像默认模板”，需要用一套硬规则重做。
- **注意事项**：
  - **要本机运行环境**：Python 或 R 及绘图库；脚本缺依赖先补，不是装上 skill 就自动有环境。
  - **它是代码产线，不是图形对象**：改图靠改脚本重跑；需要在 PPT/AI 里拖拽的，用 `cell_su7`；需要对话式改 Draw.io，用 `next-ai-draw-io`。
  - **5 个多月未更新**，29 种图型是静态清单；新图型、新规范要自己往 `assets/` 加。
  - **图鉴只作风格参考**：示例基于作者私有数据；匹配不到脚本时会继承视觉参数生成，图型是否适合你的数据仍需判断。
  - 中文标注要自备字体，否则 matplotlib/R 容易出方框。

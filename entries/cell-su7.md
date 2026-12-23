---
slug: "cell-su7"
name: "cell_su7"
repo: "yrui-cmd/cell_su7"
category: "figures"
category_label: "画图"
scenario_key: "raster-to-editable"
scenario: "我只有一张 **PNG 版示意图**，想改成能拖能改字的 PPT/AI，不想从头重画"
license: "MIT"
license_status: "declared"
install: "bash setup.sh（macOS）/ setup.ps1（Windows）；装成 Codex skill，配小描 API key"
os: ["macOS", "Windows"]
requires: ["Python 3", "PowerPoint 或 Adobe Illustrator", "小描 API 额度（约 1 元/图）"]
limits:
  - "图像要上传到第三方服务 xiaomiao-ai.com 做路径识别：未发表图/涉密图先自行评估，别直接丢"
  - "按图计费，官方口径约 1 元/张；额度消耗不受本仓库控制"
  - "Mac 的 Illustrator 分支只做过模拟测试、未在 Mac 桌面实测；Mac PPT 复用 Windows 的 OOXML 后端"
  - "还原质量逐图而异：字体替换、文字回填位置、复合路径镂空都需要对照原图核一遍"
claims_checked:
  - claim: "把 PNG 还原成可编辑 PPT 或 Illustrator，文字是真文本框"
    verdict: "partial"
    evidence: "README 描述 text-manifest → 去字 → 路径 SVG → 原生对象；本地树含 tests/test-powerpoint-e2e.ps1 与 test-illustrator-e2e.ps1，但只能证明流程存在，未复跑真图"
  - claim: "400 多个收藏"
    verdict: "unverified"
    evidence: "仓库 677★（2026-12-23 查询）；star 与 bookmark 不是同一指标，帖子未给来源"
  - claim: "MIT 开源、最近一直在更新"
    verdict: "true"
    evidence: "LICENSE=MIT；pushed_at 2026-12-19"
stars: 677
last_push: "2026-12-19"
status: "active"
verified_by: "steven"
verified_at: "2026-12-23"
related:
  scientific-figure-design: "从零画框图（Draw.io 可改）；已有位图才用 cell_su7 反推"
  cns-skills: "生成新图并排成可投版式；不做位图反向重建"
  paperdraw: "统计图/表，数字可改；不处理截图类示意图"
---

# cell_su7

**处境**：我只有一张 **PNG 版示意图**，想改成能拖能改字的 PPT/AI，不想从头重画

## 交付什么

- **来源**：[`yrui-cmd/cell_su7`](https://github.com/yrui-cmd/cell_su7)（MIT，677★，2026-09 建仓、2026-12-19 仍在更新）
- **流程**（README 与 `SKILL.md` 一致）：记录原图尺寸与每段文字的坐标/基线/字号 → 用图像编辑模型**只去字** → 人工核对图形未变形 → 提交小描做路径识别 → 按原图层级从后往前画，并把文字回填成可编辑对象。产物是原生 PPTX 或 AI + `text-manifest.json`，原图不动。
- **两个后端**：PPT 走 OOXML 直接写原生矢量（保留复合路径镂空）；Illustrator 分批绘制并保留续画。另有「快速/细节描摹」回放模式，用于演示“AI 在画图”（与科研产出无关，属于炫技功能）。
- **工程成熟度**：有 `tests/`（PPT/Illustrator e2e、跨平台、复合镂空、渐变描摹、余额显示）；有 `CHANGELOG`、锁文件、`doctor.py`。这在同类“跑脚本画图”的项目里算少见。
- **适合什么时候用**：
  - 参考文献/组会里只有位图的示意图，你想改成能改字、能换配色的版本，用于自己的论文或课件（注意版权与来源，别照抄他人作品当成自己的）。
  - 想让 AI 直接操作 PowerPoint/Illustrator 产文件，而不是输出一张新 PNG。
- **注意事项**：
  - **会外传图像**。路径识别由 `xiaomiao-ai.com` 完成，不是本地模型；未发表数据、病人影像、涉密示意图不要用。
  - **按图收费**，约 1 元/张，余额由对方服务返回；价格与可用性不受本仓库控制。
  - **Mac 上 Illustrator 分支只做过模拟测试**；要稳，优先 Windows + PowerPoint 组合。
  - 帖子里“400 多个收藏”对不上：仓库是 677★，且 star ≠ bookmark。

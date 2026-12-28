---
slug: "research-visuals"
name: "Research Visuals（Google）"
repo: "google-gemini/demolab"
category: "figures"
category_label: "画图"
scenario_key: "report-visuals"
scenario: "研究报告已经写完，要配**数据图表、剖面图、地图**，还得让它们看起来像同一个设计师做的"
license: "Apache-2.0"
license_status: "declared"
install: "npx skills add google-gemini/demolab --skill research-visuals（同一仓库还有 deep-research 可搭配）"
os: ["macOS", "Linux", "Windows"]
requires: ["Chrome/Chromium（headless 截图）", "Python 3（nb3.py）", "GEMINI_API_KEY（用 Nano Banana 3 时）"]
limits:
  - "97.5% 那组数据是 **AI 评审**（Gemini 4 系模型）盲测、40 主题 80 组对比，不是人类偏好投票；帖子写成「偏好率」会让人误读"
  - "图表与精确数据强制走 HTML/SVG + headless Chrome 截图，不能直接交给图像模型画；没有 Chrome 就没有位图产出"
  - "它是 Google 的 demo 复现仓（skills/prompts/scripts），模型可用性、API 配额随 Google 侧变化，不承诺长期兼容"
  - "默认纯白底 + 单一强调色；报告本身有深色主题或品牌色板时，要按 SKILL 的 surface 规则改，否则贴进文档会露白边"
claims_checked:
  - claim: "40 个主题盲测中获得 97.5% 偏好率"
    verdict: "true"
    evidence: "README：40-topic blind multimodal AI-judge evaluation with Gemini 4 models；deep-research+research-visuals 对 deep-research+Mermaid，80 组定向比较赢 78 组（交换对 38-0-2），即 97.5%"
  - claim: "谷歌搞的"
    verdict: "true"
    evidence: "仓库归属 google-gemini，脚本头版权为 Google LLC，Apache-2.0"
  - claim: "用 Nano Banana 3 和 HTML/SVG 制作图表、流程图、剖面图、科学插图、地图"
    verdict: "true"
    evidence: "SKILL.md routing 段按用途分流：表格写原生 Markdown/HTML、图表走 HTML+SVG 并由 headless Chrome 渲染 2x、剖面图先出无字透明 cutout 再叠 HTML 标注、地图与生物直接走 Nano Banana 3"
  - claim: "两个 skill 可搭配使用"
    verdict: "true"
    evidence: "README 把 deep-research 与 research-visuals 列为配套；后者以「verified evidence」为输入前提"
stars: 11568
last_push: "2026-12-24"
status: "active"
verified_by: "steven"
verified_at: "2026-12-25"
related:
  paperbanana: "论文方法图要候选与迭代，用它；报告配图要图表/地图/剖面，用 research-visuals"
  ccf-figure: "先决定图结构再画，用它；这里已经假定结构清楚、要的是视觉执行"
  scientific-agent-skills: "scientific-schematics 面向论文示意图并自评两轮；这里面向报告配图且强制图表走代码"
  cns-skills: "投稿级可编辑矢量主图，用它；research-visuals 产出的是排版好的 PNG + 保留 HTML 源"
  paperdraw: "纯统计图/表要数字可改，用它；这里管的是多形态视觉家族与统一视觉语言"
---

# Research Visuals（Google）

**处境**：研究报告已经写完，要配**数据图表、剖面图、地图**，还得让它们看起来像同一个设计师做的

## 交付什么

- **来源**：[`google-gemini/demolab`](https://github.com/google-gemini/demolab)（Apache-2.0，**9,560★**，2026-10 建仓、2026-12-24 更新），skill 在 `skills/research-visuals/`，另有配套的 `deep-research`。
- **核心方法叫「减法」**：先给一个不装箱的主体，只有在拿掉某个元素会破坏理解时才加框；视觉家族按用途路由，而不是一律丢给图像模型：
  - 表格与规格矩阵 → 原生 Markdown / HTML，**永远不转 PNG**
  - 图表、精确数据、时间线、软件流程 → 手写 HTML + 内联 CSS/SVG，用 `google-chrome --headless` 以 2x 截图
  - 平面示意、UI 框、分类树 → 先让 Nano Banana 3 出布局草图当参考，再在 HTML/SVG 里按已核对的几何与标签重画
  - 剖面、硬件装配、带标注的解剖 → Nano Banana 3 出**无字透明 cutout**，放在平面画布上，标注用 HTML 细引线压在空白处
  - 地图、生物与自然科学 → 直接由 Nano Banana 3 生成，只保留短标签
- **视觉规范写得很细**：统一 `#FFFFFF` 底、`#111111` 墨色、`#575B5F` 次级文字、`#D8DCE0` 细线；禁卡片框、阴影、渐变、强调边框、装饰性 pill、图号与画内来源脚注；数字用 `tabular-nums`，每个指标只出现一次。
- **交付**：保留 `visuals/01_<slug>.html` 源文件与中间稿，最终 PNG 嵌进 `report.md`，并生成 base64 内联的 `report.html`。
- **适合什么时候用**：
  - 深度研究报告、行业分析、科普长文的配图，要求风格统一且图表数值准确。
  - 需要地图、剖面图、解剖示意这类「既要有视觉表现力又要标注准确」的图。
- **注意事项**：
  - **97.5% 是 AI 评审**：README 写的是 40 主题、Gemini 4 系模型做 AI judge 的盲测，80 组里赢 78 组。不是人类读者投票，引用时要说全。
  - **没有 Chrome 就没有位图**：图表路径完全依赖 headless Chrome 截图；只用 API 生成不了精确图表。
  - **纯白底假设**：默认 `#FFFFFF` 是为了贴进白色文档。报告若用深色主题，得先改 surface 规则。
  - **demo 仓库属性**：模型与 API 配额随 Google 侧变化，不承诺长期兼容。

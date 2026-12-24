---
slug: "paperbanana"
name: "PaperBanana"
repo: "dwzhu-pku/PaperBanana"
category: "figures"
category_label: "画图"
scenario_key: "figure-candidate-batch"
scenario: "我只有**方法段落**和一句图注，没有任何参考图，想先一次看多版框架图再挑一个"
license: "Apache-2.0"
license_status: "declared"
install: "git clone 后 `uv venv` + Python 3.12，填 `configs/model_config.yaml` 的 Gemini 或 OpenRouter key，`streamlit run app.py`"
os: ["Linux", "macOS", "Windows"]
requires: ["Python 3.12", "uv", "Gemini 或 OpenRouter API key（图像生成）", "显卡非必需，生成在云端"]
limits:
  - "产物是位图 PNG：改字、改线、投稿要求矢量时仍要重画，不能像 PPTX/SVG 那样直接编辑"
  - "README 明说 Google 已就这些工作流申请专利、限制第三方商业应用；商用前必须自己评估"
  - "图像生成按张计费；一次 20 个候选等于 20 次调用，API 要支持高并发"
  - "不是 Google 官方产品：官方原始实现是 google-research/papervizagent，本仓库是社区延续版"
claims_checked:
  - claim: "8.1k+ Stars，论文入选 ICML 2026 Spotlight"
    verdict: "true"
    evidence: "dwzhu-pku/PaperBanana 8,118★（2026-12-24 查询）；README 更新日志 2026-04-30 条：accepted to ICML 2026 as a Spotlight"
  - claim: "五阶段协作：Retriever / Planner / Stylist / Visualizer / Critic"
    verdict: "true"
    evidence: "agents/ 下 retriever_agent.py、planner_agent.py、stylist_agent.py、visualizer_agent.py、critic_agent.py 均在；README 流程图同序"
  - claim: "一次并行生成最多 20 个候选，支持 2K/4K 精修"
    verdict: "true"
    evidence: "README「Parallel Generation: Generate up to 20 candidate diagrams simultaneously」与「High-Resolution Refinement: Upscale to 2K/4K」"
  - claim: "Google Research 出品"
    verdict: "false"
    evidence: "README 尾注：This is not an officially supported Google product；作者自述方法成形于 Google 实习期"
stars: 8118
last_push: "2026-12-10"
status: "active"
verified_by: "steven"
verified_at: "2026-12-24"
related:
  scientific-agent-skills: "它家的 scientific-schematics 同样多轮评审出位图，但按文档类型设阈值、只跑两轮；要一次铺 20 个候选挑稿用 PaperBanana"
  cns-skills: "最终要可编辑矢量主图时用它重画；PaperBanana 的位图只当草图"
  scientific-figure-design: "从零手绘 Draw.io 框图，精准可控但慢；PaperBanana 先出候选再定结构"
  cell-su7: "已经有位图、要反推成可编辑 PPT/AI，走 cell_su7；这里是正向生成"
  paperdraw: "统计图/表要数字可改，用 PaperDraw；PaperBanana 管概念图与架构图"
---

# PaperBanana

**处境**：我只有**方法段落**和一句图注，没有任何参考图，想先一次看多版框架图再挑一个

## 交付什么

- **来源**：[`dwzhu-pku/PaperBanana`](https://github.com/dwzhu-pku/PaperBanana)（Apache-2.0，8,118★，2026-02 建仓、2026-12-10 仍在更新）
- **五个 Agent 串成流水线**：Retriever 从 PaperBananaBench 检索相近学术插图作视觉参考 → Planner 把方法描述转成结构化绘图描述 → Stylist 按学术审美统一配色与层级 → Visualizer 调图像模型出图 → Critic 评审并要求 Visualizer 迭代。
- **四种用法**：Streamlit 网页（Generate Candidates / Refine Image 两个标签页）、`python main.py` 命令行、Colab 笔记本、Hugging Face 在线 Demo（填自己的 key）。
- **一次最多 20 个候选**，可导出 PNG 或 ZIP；对选中项做 2K/4K 放大精修。
- **可评测**：自带 PaperBananaBench 与评估脚本，能和 ground truth 对比；另发了多轮对话版 `PaperBanana-Interact`（arXiv:2608.30241）。
- **适合什么时候用**：
  - 论文方法图、模型架构图、多模块系统示意、算法流程——结构还没定，先看多个方案。
  - 组会/汇报 PPT 里的技术路线图。
- **注意事项**：
  - **产物是位图**。定稿要用矢量时，只能拿它当草图，再进 `cns-skills` / `Scientific Figure Design` 重画。
  - **专利条款**：README 说 Google 已为这些工作流申请专利，开源研究不受影响，但限制第三方商业应用。企业内部或商用前先评估。
  - **按张计费**：20 个候选就是 20 次图像生成调用，要求 API 支持高并发。
  - 帖子里“Google Research 出品”是误读：README 明确写了不是官方支持的产品。

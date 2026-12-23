---
slug: "paper2rebuttal"
name: "Paper2Rebuttal"
repo: "AutoLab-SAI-SJTU/Paper2Rebuttal"
category: "submission"
category_label: "投稿与返修"
scenario_key: "rebuttal-drafting"
scenario: "我**收到审稿意见了**，对着几页提问不知道从哪写起"
license: "无 LICENSE（默认保留所有权利）"
license_status: "declared"
install: "conda Python 3.10，配 .env 模型 key 后跑 app.py"
os: ["Linux", "macOS", "Windows"]
requires: ["Docling", "模型 API", "GPU（推荐）"]
limits:
  - "只搭框架，不替你补实验"
  - "CPU 完整流程最长约 1 小时，CUDA 约 15 分钟"
  - "数据集仍为 TODO 未放出"
claims_checked: []
stars: 572
last_push: "2026-08-04"
status: "active"
verified_by: "steven"
verified_at: "2026-12-23"
related:
  research-paper-lifecycle-skills: "合规一条龙"
---

# Paper2Rebuttal

**处境**：我**收到审稿意见了**，对着几页提问不知道从哪写起

## 交付什么

- **来源**：[`AutoLab-SAI-SJTU/Paper2Rebuttal`](https://github.com/AutoLab-SAI-SJTU/Paper2Rebuttal)（SJTU AutoLab，ACL 2026 主会论文，arXiv:2601.14171；**仓库无 LICENSE**）
- **简介**：专门解决「收到审稿意见后大脑空白」的多 Agent 返修系统，带 Web 界面（`app.py`）与 Hugging Face Demo。流程是**人工把关式**的四步：① 用 **Docling** 把论文 PDF 转结构化文本；② 把多位审稿人意见**去重合并**，拆成带优先级的 issue 清单；③ 按需检索 **arXiv** 文献补证据，先产出**应对策略 + 待办**而不是直接写漂亮话；④ 作者用自然语言改策略，确认后才生成正式回复信。
- **适合什么时候用**：
  - 返修初期搭框架：把「几页扎心提问」变成一张可执行清单，再决定哪些要补实验、哪些只能承认。
  - 多位审稿人意见互相重叠、彼此矛盾，需要先合并同类项。
- **注意事项**：
  - **只搭框架，不替你补实验**。 rebuttal 的实质证据仍要自己产；它的价值在于不漏点、不乱承诺。
  - **无 LICENSE 文件**（默认保留所有权利），fork/再分发需联系作者；论文数据集一栏仍是 TODO 未放出。
  - 需要自备模型 API（`.env` 里配 key）；conda Python 3.10。**Docling 解析很吃算力**：官方注明 CPU 跑完整流程最长约 1 小时，CUDA 约 15 分钟；在线 Demo 也可能近 1 小时。
  - 与 `research-paper-lifecycle-skills` 的分工：那个是「42 个 skill 里的 Rebuttal 技能之一」，轻量、嵌在 Agent 里，顺带做双盲/CFP 检查；这个是**独立成体系的返修工作台**，有界面、有证据检索、强制人工确认。**只打返修、要多轮策略迭代 → 这个；投稿合规一条龙顺带写 → 那个。**

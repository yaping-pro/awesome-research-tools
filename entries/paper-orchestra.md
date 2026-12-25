---
slug: "paper-orchestra"
name: "PaperOrchestra"
repo: "google-research/paper-orchestra"
category: "autonomy"
category_label: "全自动科研"
scenario_key: "research-logs-to-paper-draft"
scenario: "我已经有研究想法和实验记录，想让多 Agent 把它们整理成一份带文献综述、图表和 LaTeX 结构的论文初稿"
license: "Apache-2.0"
license_status: "declared"
install: "Conda 创建 Python 3.11 环境、安装 requirements.txt；配置 Gemini/Vertex AI 或 OpenAI 及 Semantic Scholar API 后运行 paper_writing_cli.py"
os: ["Linux", "macOS", "Windows"]
requires: ["Python 3.11 / Conda", "LLM API 凭据（Gemini/Vertex AI 或 OpenAI）", "Semantic Scholar API key", "LaTeX 模板与 idea/experimental_log 原始材料"]
limits:
  - "这是多 Agent 成稿框架，不是研究验证器；输出中的引用、数字、实验结论、新颖性与图表都必须由作者对原始数据逐项核对，禁止把草稿当可直接投稿论文"
  - "论文研究所用数据集未包含在仓库，README 表示将另行发布；作者实验与对比结果暂不能按仓库复现"
  - "调用 Gemini/Vertex/OpenAI 与 Semantic Scholar 需要自备凭据，模型调用会产生外部数据披露与配额/费用；不要把受限未发表材料送入未经批准的服务"
  - "仓库仅提供 CVPR 2025 与 ICLR 2025 示例模板；其他会议模板需自行提供并核对最新 CFP/格式要求"
  - "虽有 `--use_plotting` 自动绘图选项，默认关闭；不开时必须自行准备 figures，否则编译可能失败"
claims_checked:
  - claim: "Google Cloud AI Research 团队的多 Agent 论文写作框架"
    verdict: "true"
    evidence: "README 作者署名单位为 Google Cloud AI Research；仓库归属 google-research"
  - claim: "可从研究想法和实验日志串起文献检索、写作、修改、绘图并生成 LaTeX"
    verdict: "true"
    evidence: "paper_writing_cli.py 要求 raw_materials_dir 与 latex_template_dir；参数含 idea_sparse.md、experimental_log.md、use_plotting；README 描述 Outline/Literature/Section Writing/Content Refinement/Plotting agent"
  - claim: "支持 Gemini、OpenAI 等模型与会议模板"
    verdict: "partial"
    evidence: "README 支持 Gemini/Vertex AI 和 OpenAI；仓库示例只有 CVPR 2025 与 ICLR 2025 模板，需自备其余模板"
  - claim: "作者评测可由仓库直接复现"
    verdict: "false"
    evidence: "README Dataset 明确写明论文使用的数据集未包含在代码仓库，将来另行发布"
stars: 8311
last_push: "2026-12-21"
status: "active"
verified_by: "steven"
verified_at: "2026-12-25"
related:
  ai-scientist: "要让 Agent 自主提出并实验验证新研究方向，用它；已有思路和实验日志要整理成 LaTeX 初稿，用 PaperOrchestra"
  best-paper-writing-skill: "要按获奖论文范式逐节起草和规划图，用它；要多 Agent 从原始想法/日志拼出整篇 LaTeX 毛坯，用 PaperOrchestra"
  texagent-aaai: "已有 LaTeX 文稿要闭环修改、编译并检查最终 PDF，用它；尚无初稿、要从研究材料生成草稿，用 PaperOrchestra"
---

# PaperOrchestra

**处境**：我已经有研究想法和实验记录，想让多 Agent 把它们整理成一份带文献综述、图表和 LaTeX 结构的论文初稿

## 交付什么

- **来源**：[`google-research/paper-orchestra`](https://github.com/google-research/paper-orchestra)（Apache-2.0，8,311★，2026-05 建仓，2026-12-21 更新），Google Cloud AI Research 团队项目。
- **输入与输出**：把 idea、实验日志等放入 `raw_materials_dir`，提供会议 LaTeX 模板，运行 CLI；Outline、Literature Review、Section Writing、Content Refinement 与 Plotting agents 协作，产出 LaTeX 初稿。`--use_plotting` 默认是 **False**；若不启用绘图需自己准备图，否则编译可能失败。
- **适合什么时候用**：你有真实的研究问题、结果与日志，但从资料到论文初稿的组织成本很高；希望先得到一份可编辑的 LaTeX 毛坯，再逐条核验和重写。
- **注意事项**：
  - **把它当初稿生成器，不是自动科研背书**。核对每条引用是否存在且支持对应说法；核对实验日志与文中数字一致；检查图表是否从真实数据生成。模型流畅不代表研究完成或论文可投稿。
  - **作者实验的数据集不在仓库**：README 说之后另行发布，所以目前只能判断源码流程存在，不能据此宣称其论文评测可复现。
  - 需要模型 API 和 Semantic Scholar API；调用可能产生费用，也会把输入发往服务端，敏感研究材料先按机构政策处理。
  - 示例模板只有 CVPR 2025、ICLR 2025；模板与投稿规范必须按目标会议当年官方文件更新核验。
  - Conda + Python 3.11、`requirements.txt` 含多个模型/PDF/图像依赖；安装不算轻量。

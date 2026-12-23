---
slug: "ai-scientist"
name: "AI-Scientist（Sakana）"
repo: "SakanaAI/AI-Scientist"
category: "autonomy"
category_label: "全自动科研"
scenario_key: "autonomous-research"
scenario: "我想亲眼看看 AI 能不能自己跑完一轮科研"
license: "非 OSI：The AI Scientist Source Code License"
license_status: "declared"
install: "conda 建环境 + texlive，按 README 跑"
os: ["Linux"]
requires: ["NVIDIA CUDA", "texlive-full", "Python 3.11"]
limits:
  - "会执行 LLM 写的代码，必须容器化断网"
  - "每模板 50 ideas 的跑法成本真实"
  - "许可含使用限制，商用前逐条读"
claims_checked:
  - claim: "论文有 ICML 版本"
    verdict: "unverified"
    evidence: "仓库 CITATION 指 arXiv:2408.06292 预印本；v2 是另一个仓库"
stars: 15174
last_push: "2026-12-09"
status: "active"
verified_by: "steven"
verified_at: "2026-12-23"
related:
  taste-amplifier: "人主导的选题"
---

# AI-Scientist

**处境**：我想亲眼看看 AI 能不能自己跑完一轮科研

## 交付什么

- **来源**：[`SakanaAI/AI-Scientist`](https://github.com/SakanaAI/AI-Scientist)（The AI Scientist Source Code License，Responsible AI License 衍生，**非 OSI 开源**）
- **简介**：Sakana AI 的**全自动科研流水线**：LLM 生成研究 idea → 写实验代码 → 跑实验 → 写论文 → 自动评审，四段串起来无人值守跑完。自带三个模板（NanoGPT、2D Diffusion、Grokking），社区模板不维护。提供 `launch_scientist.py` 与 `review_ai_scientist` 评审入口，官方放出 10 篇示例论文（多为 Grokking / 扩散模型方向）。
- **适合什么时候用**：
  - 想亲眼看清「全自动科研」当前能到哪一步，或复现论文里的实验配置。
  - 只需要它生成 3 个选题节省读文献时间（推文里的降级用法），而不是全流程开跑。
- **注意事项**：
  - **这是研究范式参考，不是日常提效工具**。环境要求 Linux + NVIDIA CUDA + `texlive-full` + Python 3.11（conda），模型需 GPT-4o/o1 或 Claude 3.5 以上；论文里 **50 ideas/模板** 的跑法账单是真金白银。
  - **它真的会执行 LLM 写的代码**（可装包、可联网、可起进程）：官方 README 自己写了 Caution，务必用 `experimental/Dockerfile` 容器化并断网。
  - **许可不是 Apache/MIT**：Source Code License 带使用限制（如不得用于监控类用途），分发需附带完整许可文本；商用前逐条读。
  - 推文「论文有 ICML 版本」**未核实**——仓库 CITATION 引的是 arXiv:2408.06292（2024 预印本）。v2（workshop 级自动发现）是另一个仓库 `SakanaAI/AI-Scientist-v2`。
  - 与附录里被拒的 `InsightPro` 的区别：这个是**可跑通的端到端系统**，那个只是论文的 benchmark/prompt 工件。

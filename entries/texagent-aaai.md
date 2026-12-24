---
slug: "texagent-aaai"
name: "TexAgent Skills（PKU）"
repo: "xrh917/Texagent-aaai"
category: "submission"
category_label: "投稿与返修"
scenario_key: "latex-closure"
scenario: "我要让 AI **直接改 LaTeX 源码**、重编译、再验 PDF"
license: "MIT"
license_status: "declared"
install: "复制 skills/runtime/ 下 7 个目录到论文项目 .agents/skills/"
os: ["Linux", "macOS"]
requires: ["Python 3.10+", "TeX Live extra", "Node 22 + Codex CLI 0.164.0"]
limits:
  - "新仓（2026-12-05 建仓），成熟度靠论文背书，不是社区长期打磨的产物"
  - "`latex-submission-review` 只审不改：匿名性、跨文件一致性的问题会报出来，改仍要你自己动手或另起一轮"
  - "官方 quick start 以 Ubuntu 22.04 为目标"
claims_checked:
  - claim: "750 项任务、平均完成度 61.4%→85.6%"
    verdict: "true"
    evidence: "arXiv:2612.28517 摘要：0.614→0.856，三种 agent–model 组合"
stars: 100
last_push: "2026-12-12"
status: "active"
verified_by: "steven"
verified_at: "2026-12-24"
related:
  zlab-ai-paper-checking: "内容规范"
  paperdoctor: "论文↔代码"
---

# Texagent-aaai

**处境**：我要让 AI **直接改 LaTeX 源码**、重编译、再验 PDF

## 交付什么

- **来源**：[`xrh917/Texagent-aaai`](https://github.com/xrh917/Texagent-aaai)（北京大学，MIT，AAAI 2027 接收，arXiv:2612.28517）
- **简介**：**7 个 LaTeX 领域的 Agent skill + 一套基准**。6 个任务型 skill + 1 个共享工作流：`latex-source-understanding`（读懂项目结构）、`latex-grounded-authoring`（有据可依地改内容：公式、表、图、算法重建，锚点内插入）、`latex-consistency-sync`（跨文件同步标题/术语/宏/数字/引用/主张，还要防“长得一样的诱饵”）、`latex-layout-template`（期刊模板迁移与版式）、`latex-build-repair`（编译错误诊断修复）、`latex-submission-review`（投稿前审：venue 规则、渲染版式、匿名性、checklist、引用完整性、AI 味——**只审不改**）、`texagent-latex-workflow`（串起来的总流程）。
- **它真正的贡献不是 skill 而是验收标准**：论文把“可靠的科学写作”定义为三个闭环——**Run Closure**（能编译通过）、**Synchronization Closure**（跨文件信息一致）、**Delivery Closure**（交付物可用），并要求 agent **改完重新编译、看最终 PDF、用实际证据验证**，而不是只改源码就说完成了。
- **量化结果（来自论文摘要，可核）**：自建 **TexAgentBench**，750 个仓库级任务、六大任务族 / 21 个子类型；三种 agent–model 组合在引入 skill 后平均 Completion 从 **0.614 提升到 0.856**。
- **适合什么时候用**：
  - 你让 AI 改 LaTeX，它说“已修改”，但编译不过 / 图表编号和正文对不上 / 匿名投稿泄漏作者信息——这套 skill 就是针对这三类事故。
  - 需要从会议模板迁到期刊模板，或反过来。
- **注意事项**：
  - **仓库只有 1★、2026-12-05 建仓**；它更像是论文的配套发布物（benchmark + skills + 评测代码），成熟度靠论文背书而非社区。
  - 环境要求不轻：**Python 3.10+、完整 TeX Live（含 extra）、Node 22 + Codex CLI 0.164.0**，官方 quick start 明确以 Ubuntu 22.04 为目标；macOS 需自备 MacTeX 并自行验证 `run_example.py`。
  - 装法不是 marketplace 而是**复制目录**：把 `skills/runtime/` 下 7 个文件夹放进论文项目的 `.agents/skills/`，再在该项目里启动 Codex。
  - 与 `zlab-ai-paper-checking`（写作规范体检）和 `paperdoctor`（论文↔代码一致性）的分工：那两个审**内容与论证**；这个审**工程闭环**——能不能编译、跨文件是否一致、投稿包是否完整。
- **已验证**：本地 7 个 `SKILL.md` 与帖子所列能力逐一对应；arXiv 摘要确认为 750 任务、0.614 → 0.856。

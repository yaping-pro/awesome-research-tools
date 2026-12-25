---
slug: "paperjury"
name: "PaperJury"
repo: "Spark-To-Paper-Skills/paperjury"
category: "submission"
category_label: "投稿与返修"
scenario_key: "review-triage-latex"
scenario: "我手上有一堆审稿意见（或 AI 预审结果），要判断**哪些真必须改、哪些是审稿人读错了**，然后把有效的直接改进 LaTeX"
license: "MIT"
license_status: "declared"
install: "Claude Code：/plugin marketplace add Spark-To-Paper-Skills/paperjury 后 /plugin install paperjury@Spark-To-Paper-Skills；Codex 用户另装 paperjury-codex（需 Node.js）"
os: ["any"]
requires: ["Claude Code 主仓；Codex 另有移植版", "Node.js", "LaTeX 工具链（编译守卫用）"]
limits:
  - "只做 CS 会议 LaTeX 稿的评审与直改；官方明说 not for 从零写论文、生成图、写正式 rebuttal"
  - "主仓 2026-08-14 后未再更新（4 个多月）；Codex 移植版 2026-08-09 后未更新。主仓约 1.2k★，热度不等于评审已校准"
  - "裁决是启发式投票：quorum ≥ 80%、单侧 > 60% 才定论，否者升到 12 人陪审；这是流程纪律，不是学术判断"
  - "重大实质修改要你显式授权，且 close criterion 只能靠改已有文字满足，不能靠补新实验"
claims_checked:
  - claim: "模拟多个不同方向的审稿人做一轮预审"
    verdict: "true"
    evidence: "SKILL.md：reviewer 隔离 fan-out，每人只拿到被引用的稿件上下文，无交叉影响；每条 weakness 必须附 verbatim quote，『引不出原文 = 没读』"
  - claim: "反过来审查 AI 审稿人提出的意见"
    verdict: "true"
    evidence: "SKILL.md 第 7 步 trial：对每条 substantive-major 先做全稿 DEFENSE，再由 5 名 decorrelated jurors 投票（可扩到 12），结论 ∈ {invalid-drop, valid-fixable, author-required, escalate}"
  - claim: "能直接修改 LaTeX 源文件"
    verdict: "true"
    evidence: "仓库含 11 个 Node 脚本：apply-patch、anchor-diff、compile-guard、compliance-check、ledger、journal、cross-ref 等；改稿走 edit-safety 链并在授权后落最小补丁"
  - claim: "支持 Codex"
    verdict: "true"
    evidence: "主仓 README 提供 Claude Code marketplace 安装；同组织另有 MIT 的 `paperjury-codex` 移植版，独立维护，最近推送 2026-08-09"
  - claim: "MIT 开源"
    verdict: "true"
    evidence: "主仓及 Codex 移植版均为 MIT；主仓 1,232★（2026-12-25 查询），Codex 移植版 240★"
stars: 1232
last_push: "2026-08-14"
status: "active"
verified_by: "steven"
verified_at: "2026-12-25"
related:
  academic-research-skills: "它管从调研到定稿的整条流水线（CC BY-NC）；PaperJury 只做评审裁决与 LaTeX 直改，MIT 可商用"
  texagent-aaai: "改 LaTeX 后要保证编译与跨文件一致，用它；要看『这条意见该不该改』，用 PaperJury"
  paper2rebuttal: "要写给审稿人的正式回复，用它；只想自己先判断哪些意见成立，用 PaperJury"
  zlab-ai-paper-checking: "规范体检清单；PaperJury 会为每条意见走投票裁决并留台账"
---

# PaperJury

**处境**：我手上有一堆审稿意见（或 AI 预审结果），要判断**哪些真必须改、哪些是审稿人读错了**，然后把有效的直接改进 LaTeX

## 交付什么

- **来源**：[`Spark-To-Paper-Skills/paperjury`](https://github.com/Spark-To-Paper-Skills/paperjury)（MIT，1,232★，2026-06 建仓、2026-08-14 最后更新）；Claude Code 主仓。Codex 用户用同组织的 [`paperjury-codex`](https://github.com/Spark-To-Paper-Skills/paperjury-codex) 移植版（MIT，240★，最近更新 2026-08-09）。
- **三种模式**：direct-edit（最常见：你说「把这段改成…」，它直接改 LaTeX 或 Markdown）、review（投稿前挑刺）、auto（目标驱动的评审—修改循环）。
- **协议是它真正的价值**（`SKILL.md` 九步）：评审者隔离读完**整篇**才给意见，每条必须**逐字引用原文**，引不出就算没读 → 语义去重合并 → 机械问题走 polish、实质重大问题进「trial」：先全稿辩护，再由 5 名**互不通信**的陪审（可扩到 12）投票，quorum ≥ 80% 且单侧 > 60% 才定论，结论分 `invalid-drop` / `valid-fixable` / `author-required` / `escalate` → 改前做 recall-audit（捞回被误杀的意见）→ **作者授权**后才落最小补丁 → 编译守卫与合规检查。
- **11 个 Node 脚本承担确定性部分**：`apply-patch`、`anchor-diff`、`compile-guard`、`compliance-check`、`ledger`、`journal`、`cross-ref`、`doctor` 等，还有 tests。
- **适合什么时候用**：
  - 拿到审稿意见，先判断真伪与优先级，再动手改。
  - 想直接改 `.tex`，又要保证改完能编译、不把日志漏进正文。
- **注意事项**：
  - **只管 CS 会议 LaTeX 稿**。官方写明不用于从零写论文、生成图、写正式 rebuttal——这三件事本目录各有条目。
  - **投票不等于学术判断**。80% / 60% 是流程纪律，防止单条误读被当真；真正的实验不足它只会标 `author-required`。
  - **4 个多月未更新**，小仓维护风险自负；首次用先跑 `scripts/doctor.js` 看环境。

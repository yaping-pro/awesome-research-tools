---
slug: "zlab-ai-paper-checking"
name: "ZLab 论文自查"
repo: "zlab-princeton-internal/ai-paper-checking"
category: "audit"
category_label: "自查与核验"
scenario_key: "manuscript-audit"
scenario: "LaTeX 定稿了，想全面体检一遍"
license: "MIT"
license_status: "declared"
install: "按仓库 README 装入 agent skills 目录"
os: ["any"]
requires: ["Agent Skills 运行时"]
limits:
  - "纯写作规范体检，不核对代码实现"
claims_checked: []
stars: 325
last_push: "2026-05-11"
status: "active"
verified_by: "steven"
verified_at: "2026-12-23"
related:
  paperdoctor: "论文↔代码一致性"
---

# zlab-ai-paper-checking

**处境**：LaTeX 定稿了，想全面体检一遍

## 交付什么

- **来源**：[`zlab-princeton-internal/ai-paper-checking`](https://github.com/zlab-princeton-internal/ai-paper-checking)（普林斯顿大学刘壮课题组）
- **简介**：专为 Claude Code（官方推荐 Opus + max effort，也可用于 Codex/Gemini CLI）设计的论文审查 Prompt（含 `PROMPT.md` 与 `PROMPT_CN.md`），系统检查论文逻辑、格式、图表与参考文献问题。
- **适合什么时候用**：
  - **投稿前最后几轮自查**：把论文源码目录交给 Coding Agent，按 `PROMPT.md` 和 `PROMPT_CN.md` 自动跑一轮全面体检，揪出低级疏漏、前后不一致和表述问题。

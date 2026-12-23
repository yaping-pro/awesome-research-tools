---
slug: "zlab-writing-guide"
name: "ZLab 顶会写作规范"
repo: "zlab-princeton-internal/writing-guide"
category: "writing"
category_label: "动笔写作"
scenario_key: "writing-standards"
scenario: "我不知道顶会论文的「规矩」，或者导师说我故事没讲清"
license: "CC-BY-4.0"
license_status: "declared"
install: "把仓库内容作为规范阅读或整体拷入 agent 的 skills 目录"
os: ["any"]
requires: ["Agent Skills 运行时"]
limits:
  - "是规范与检查清单，不是自动改写器"
  - "内部仓库，无权限时克隆失败属预期"
claims_checked: []
stars: 3440
last_push: "2026-12-23"
status: "active"
verified_by: "steven"
verified_at: "2026-12-23"
related:
  best-paper-writing-skill: "出初稿"
---

# zlab-writing-guide

**处境**：我不知道顶会论文的「规矩」，或者导师说我故事没讲清

## 交付什么

- **来源**：[`zlab-princeton-internal/writing-guide`](https://github.com/zlab-princeton-internal/writing-guide)（普林斯顿大学刘壮课题组）
- **简介**：中英双语的 AI 顶会论文写作实战规范，内容涵盖以读者为中心的叙事原则、核心贡献提炼（如“好论文通常只引入 1 个新术语”“2–3 句话讲清贡献”）、段落结构、LLM 使用规范、投稿与 arXiv/开源发布流程。
- **适合什么时候用**：
  - **开题动笔前**通读一遍，避免边写边返工（仓库提示即使有初稿，按规范打磨通常也需数天）。
  - 导师反馈“故事没讲清楚”“创新点不突出”时，逐条对照自查。
  - 可直接作为上下文规则喂给 AI，让 AI 按该规范帮你改写或审阅段落。

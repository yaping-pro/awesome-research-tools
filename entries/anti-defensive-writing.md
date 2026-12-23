---
slug: "anti-defensive-writing"
name: "Anti-Defensive Writing"
repo: "Kiterlin/anti-defensive-writing"
category: "writing"
category_label: "动笔写作"
scenario_key: "claim-strength"
scenario: "我的结论**明明有证据，却写得像在提前认错"
license: "MIT"
license_status: "declared"
install: "复制 SKILL.md 所在目录到 skills 目录"
os: ["any"]
requires: ["Agent Skills 运行时"]
limits:
  - "纯规范无脚本无评测，弱模型易删过头"
  - "2026-10 后未更新"
  - "管不了相关性夸大成因果"
claims_checked: []
stars: 2783
last_push: "2026-10-17"
status: "active"
verified_by: "steven"
verified_at: "2026-12-23"
related:
  aigc-reduce: "治机器味"
---

# anti-defensive-writing

**处境**：我的结论**明明有证据，却写得像在提前认错

## 交付什么

- **来源**：[`Kiterlin/anti-defensive-writing`](https://github.com/Kiterlin/anti-defensive-writing)（MIT，**2,756★**，2026-06 建仓、2026-10-17 最后更新）
- **简介**：治「防御性写作」的 skill——不是让你吹牛，而是**让表达力度对齐证据强度**。Core Rule 只有一句：**直接把主张说出来**（主张什么、证据显示什么、方法做了什么），不要默认去解释文本“没有主张什么、没有证明什么、没有涵盖什么”。语气定义为「作者向读者解释论证」，而不是「作者在跟想象中的审稿人谈判」。先给**检测清单**（无谓免责声明、重复的“本文不声称…”、过度 hedge、把 caveat 放在高影响位置、以局限开头的段落、自我削弱的贡献陈述、多余的 not X but Y、滥用 however/nevertheless），再给**改写程序**：先把每个防御句按功能分类（无谓免责 / 必要范围条件 / 真实方法局限 / 有用概念对比 / 有证据的限定 / 冗余澄清），只删前一类；必要的局限**写一次、放对位置**（方法/讨论/Limitations），不准散落进摘要、引言、贡献段、结论。
- **适合什么时候用**：
  - Discussion、Conclusion、贡献陈述写得一路「仅初步」「在一定程度上可能」，读完不知道你到底发现了什么。
  - 审稿返修时被说“结论过强”或“结论过弱”两个方向都踩过——它给的是同一套判定规则，不是简单加/减 hedge。
- **注意事项**：
  - **纯写作规范 skill，没有脚本、没有评测**：效果完全取决于执行模型的语感；同一条「够不够必要」的判断，弱模型容易删过头（把真实的统计不确定性一起删掉），建议先拿 `examples/` 里的三份对照样例试。
  - **不是「去掉所有限定」**：把它当“把该说的说清楚”，而不是“把话说满”；相关性夸大成因果、样本量不足却下普适结论，它管不了也不该管。
  - **2026-10 后未再更新**（两个月），CI 与 issue 模板齐全，但无版本号演进记录。
  - 与 `aigc-reduce` 的分工：那个治「**机器味**」（模板句、同义词轮换、检测器信号）；这个治「**立场弱**」（自我否定、无谓免责）。两个一起用不冲突：先立住主张，再去机器味。

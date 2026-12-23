---
slug: "p-accept"
name: "P-Accept"
repo: "mikutyan4/P-Accept"
category: "audit"
category_label: "自查与核验"
scenario_key: "acceptance-forecast"
scenario: "我想知道**这稿能不能中**，跟往年录用差在哪"
license: "MIT"
license_status: "declared"
install: "按 README 起本地 Web GUI 或接入 agent"
os: ["any"]
requires: ["Python 3", "本地模型权重"]
limits:
  - "AUC≈0.72 的相对定位，不替代真实评审"
  - "22 个会议 55,787 篇，覆盖不到的方向无参照"
claims_checked: []
stars: "1631"
last_push: "2026-12-23"
status: "active"
verified_by: "steven"
verified_at: "2026-12-23"
related:
  research-paper-lifecycle-skills: "投稿合规检查"
---

# P-Accept

**处境**：我想知道**这稿能不能中**，跟往年录用差在哪

## 交付什么

- **来源**：[`mikutyan4/P-Accept`](https://github.com/mikutyan4/P-Accept)
- **简介**：投稿前论文录用评估与模拟同行评审工具（目前仓库已演进至 v4.1）。内置 **22 个会议、55,787 篇**论文记录，通过本地 TF-IDF 检索往年同领域论文作为锚点，去除识别信息后与你的草稿**匿名混排评估**，并结合历史录用率校准，输出多维度评分、审稿意见与分析报告。支持注册为 Codex / Claude / Gemini / Cursor Skill。
- **适合什么时候用**：
  - **投稿前 1–4 周摸底**：评估手稿相对目标顶会（ICLR、NeurIPS、ICML、CVPR、ACL、ISCA、ASPLOS 等）往年录用论文的差距，定位需要补强实验或重写的部分。
- **注意事项**：其 ICLR 2025 基准预测 AUC 约为 0.723，只能作为相对定位与修改参考，**不能替代真实实验与人类同行评审**；且主要覆盖 AI 与计算机系统会议。

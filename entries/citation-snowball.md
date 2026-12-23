---
slug: "citation-snowball"
name: "Citation Snowball"
repo: "Andy-LZH/citation-snowball"
category: "literature"
category_label: "文献与调研"
scenario_key: "literature-snowball"
scenario: "我只有**一篇**喜欢的论文，想顺着它读下去"
license: "MIT"
license_status: "declared"
install: "按 README 运行脚本（纯标准库）"
os: ["any"]
requires: ["Python 3", "S2_API_KEY（建议）"]
limits:
  - "无 S2 key 时走公共池，单次 5–20 分钟"
  - "小众项目，更新停滞"
claims_checked: []
stars: 58
last_push: "2026-10-27"
status: "active"
verified_by: "steven"
verified_at: "2026-12-23"
related:
  hyperresearch: "问题驱动调研"
---

# citation-snowball

**处境**：我只有**一篇**喜欢的论文，想顺着它读下去

## 交付什么

- **来源**：[`Andy-LZH/citation-snowball`](https://github.com/Andy-LZH/citation-snowball)（MIT）
- **简介**：从一篇你喜欢的论文出发，沿引用关系**双向滚雪球**的 Agent Skill（Claude Code / Codex / Copilot）。数据源为 Semantic Scholar、OpenAlex、arXiv、GitHub、Hugging Face；输出五类清单——优先读的 5–8 篇、可比方法与 baseline、奠基经典、重要后续引用、近期受关注的模型——并附代码仓、Star 数与「为什么读它」，可导出 Markdown 与 BibTeX。
- **适合什么时候用**：
  - 刚进一个新方向，需要一份有依据而非拍脑袋的阅读顺序。
- **注意事项**：**小众项目（两位数 star，2026-10 后未再更新）**，只当轻量工具用；纯标准库，无需 `pip install`，但强烈建议申请免费 `S2_API_KEY`，否则走公共池单次要 5–20 分钟。`gh auth login` 后 star 数才准确。

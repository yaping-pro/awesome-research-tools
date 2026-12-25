---
slug: "ccf-figure"
name: "CCF-Figure"
repo: "Deepshare-Official/CCF-Figure"
category: "figures"
category_label: "画图"
scenario_key: "figure-structure-choice"
scenario: "AI 画的图全是“左边输入—中间模型—右边输出”，我想**按论文类型换一种图结构**再让模型画"
license: "MIT"
license_status: "declared"
install: "把仓库复制到 Claude Code 或 Codex 的 skills 目录（个人级或项目级均可），无脚本依赖"
os: ["any"]
requires: ["Claude Code 或 Codex", "另配图像生成模型（它只产出提示词）"]
limits:
  - "它**不画图**：只输出英文绘图提示词，实际出图要靠你接的图像模型，且成图后科学准确性仍要人核"
  - "2026-06-15 单次提交后再无更新；7 类论文 / 11 种结构是静态清单，没覆盖 agentic、多智能体协作这类新写法"
  - "偏 AI/CS 顶会语境（NeurIPS/ICML/CVPR/ACL），医学、地学等领域的图式规范不在其内"
claims_checked:
  - claim: "自动识别 7 种科研论文类型，从 11 种科研图结构中匹配布局"
    verdict: "true"
    evidence: "figure-types.md Section 1 主表列 A–G 共 7 类（方法/机制/评测/规律/机器人/交叉/综述）；Section 2 有编号 1–11 的图示规范"
  - claim: "禁止无条件套用三段式模板"
    verdict: "true"
    evidence: "SKILL.md Role 段：prohibited from mechanically applying the left-input → center-model → right-output three-column template unless the paper genuinely fits"
  - claim: "检查图像的信息密度与逻辑表达"
    verdict: "true"
    evidence: "SKILL.md Step 5 Self-Check 含 “Is the information density excessive? → trim to one clear visual storyline” 等逐项清单；Step 6 提供结构 vs 外观两类迭代"
  - claim: "MIT 开源"
    verdict: "true"
    evidence: "LICENSE 为 MIT；仓库 324★（2026-12-25 查询）"
stars: 324
last_push: "2026-06-15"
status: "active"
verified_by: "steven"
verified_at: "2026-12-25"
related:
  paperbanana: "它负责「画出来」并给 20 个候选；先把图结构定下来再用它，别拿它当结构顾问"
  scientific-agent-skills: "scientific-schematics 直接出位图并自评两轮；这里是画之前的结构决策层"
  scientific-figure-design: "结构定了想精确控制坐标与连线，用 Draw.io 那套手绘"
  topconf-figure-gallery: "先看同类顶会主图找版式；这里给的是可复用的结构分类与提示词"
  cns-skills: "要可编辑矢量主图时用它落地；CCF-Figure 只到提示词"
---

# CCF-Figure

**处境**：AI 画的图全是“左边输入—中间模型—右边输出”，我想**按论文类型换一种图结构**再让模型画

## 交付什么

- **来源**：[`Deepshare-Official/CCF-Figure`](https://github.com/Deepshare-Official/CCF-Figure)（MIT，324★，2026-06 建仓，之后未再更新）
- **四个文件**：`SKILL.md`（SOP 六步）、`figure-types.md`（**7 类论文 × 11 种图示**的对照表与逐种设计规范，另附 5 类常见失败模式与诊断流程）、`prompt-template.md`（提示词拼装模板）、`README.md`。
- **SOP 的实质**：Step 1 收论文信息 → Step 2 判论文类型（方法/机制/评测/规律/机器人/交叉/综述）→ Step 3 选图示结构（方法总览、系统框架、模型架构、机制示意、闭环反馈、多面板、趋势总结、评测流程、对比式方法、数据构建、跨学科框架）→ Step 4 拼英文提示词 → Step 5 交付前自检（信息密度、是否说明论文类型、是否退回三段式）→ Step 6 区分“结构问题”与“外观问题”再迭代。
- **最有价值的一句写在角色定义里**：任务不是把论文美化，而是把复杂文本转成“逻辑准确、结构清楚、信息密度高、噪声低”的图；除非论文真的符合，否则**禁止**套用三段式。
- **适合什么时候用**：
  - 方法图/架构图反复长一个样，想换结构（层级、嵌套、并行、闭环、多尺度）。
  - 想让模型先判断“这篇论文该用哪种图”，而不是直接出图。
- **注意事项**：
  - **它不产图**。最终输出是英文提示词，Claude Code 内可直接接图像模型，Codex 下需你自己粘到画图工具。
  - **半年未更新**，清单是静态的；agentic / 多智能体这类新结构没纳入。
  - 领域偏 AI/CS 顶会；医学影像、地学等有各自图式规范，别硬套。

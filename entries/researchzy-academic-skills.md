---
slug: "researchzy-academic-skills"
name: "Researchzy Academic Skills"
repo: "Researchzy/Researchzy-academic-skills"
category: "literature"
category_label: "文献与调研"
scenario_key: "systematic-review-ledger"
scenario: "我要做**系统综述或 Meta 分析**，检索过程、每条排除理由、PRISMA 流程都得留下能被人复查的台账"
license: "Apache-2.0"
license_status: "declared"
install: "/plugin marketplace add Researchzy/Researchzy-academic-skills 然后按需 /plugin install researchzy-evidence@researchzy（Codex 用 codex plugin add，同一套）"
os: ["any"]
requires: ["Claude Code / Codex / DeepSeek Harness 任一", "Python 3（部分统计脚本）", "检索插件需 Researchzy 账号"]
limits:
  - "只有 `researchzy` 这一个插件需要 Researchzy 账号（商业服务 researchzy.com）；其余 7 个装完即用。账号的额度与收费政策不在仓库里，自己去看"
  - "全文获取顺序是 Researchzy 自有 PDF → 开放获取（PMC / Unpaywall / arXiv）→ 你自己的 Elsevier/Springer/IEEE API key；「自有 PDF 库」的授权基础无法从仓库核实"
  - "41 个 skill 全装会挤占上下文：官方本身就是 8 个插件分开的，按需要装"
  - "PRISMA 流程是从台账算出来的，但纳入研究的数据提取质量仍要你抽查；台账正确不等于分析正确"
claims_checked:
  - claim: "集成 41 个科研 Agent Skills，分 8 个插件"
    verdict: "true"
    evidence: "本地统计：plugins/ 下 8 个目录，**/skills/*/SKILL.md 共 41 个"
  - claim: "接入约 2.5 亿篇学术论文的检索服务"
    verdict: "unverified"
    evidence: "README 徽章与正文均写 250M；索引在服务端，仓库内无法验证条数，也未说明覆盖边界"
  - claim: "记录检索与排除理由，并区分已读全文与仅有元数据"
    verdict: "true"
    evidence: "researchzy-systematic-review 的 SKILL 描述：搜索日志带日期与计数、每条排除给带引文的理由、PRISMA 2020 由 per-record ledger 计算"
  - claim: "参考文献真实性核验，且引用必须附支持该句的引文"
    verdict: "true"
    evidence: "README：citation finder 只提供带 supporting quote 的论文，找不到就明说搜了什么；researchzy-reference-check 同名技能存在"
  - claim: "Apache-2.0"
    verdict: "true"
    evidence: "LICENSE 为 Apache-2.0；例外是 researchzy-download，单独 MIT"
stars: 30
last_push: "2026-12-19"
status: "active"
verified_by: "steven"
verified_at: "2026-12-24"
related:
  literature-review-toolkit: "它做引文网络与 APA 规范、逐条 DOI 验真；这里是协议驱动的筛选与 Meta 分析台账，两者可串起来"
  research-paper-lifecycle-skills: "42 个轻量技能覆盖论文生命周期，适合顺手用；要做正式系统综述，用 Researchzy 的证据链"
  scientific-agent-skills: "177 个技能偏「包/数据库操作手册」；Researchzy 偏「流程与台账」，且检索依赖自家索引"
  biomcp: "查变异/通路/临床试验用 biomcp；系统综述要 PRISMA 台账用这个"
---

# Researchzy Academic Skills

**处境**：我要做**系统综述或 Meta 分析**，检索过程、每条排除理由、PRISMA 流程都得留下能被人复查的台账

## 交付什么

- **来源**：[`Researchzy/Researchzy-academic-skills`](https://github.com/Researchzy/Researchzy-academic-skills)（Apache-2.0，30★，2026-11 建仓、2026-12-19 更新）
- **8 个插件、41 个 skill**（本地计数一致）：`researchzy`（检索与文献综述，需账号）、`researchzy-reading`（读论文、下载全文、Paper Card）、`researchzy-manuscript`（统计、投稿包、slides、grant）、`researchzy-evidence`（系统综述、偏倚风险、Meta 分析）、`researchzy-language`（翻译润色，公式与引用先遮蔽）、`researchzy-thesis`（开题到学位论文）、`researchzy-social`（问卷、路径模型）、`researchzy-clinical`（方案、注册、生存分析）。
- **证据链是它真正的卖点**：编码过的方案 → 检索日志（日期+命中数）→ 去重 → 题录/全文筛选，每条排除给**带引文的理由** → PRISMA 2020 由 per-record ledger 算出来，不是手填 → 偏倚风险用你注册的工具、每个判断附全文引文 → Meta 分析声明每次换算、报异质性与预测区间。
- **引用核验**：找引用时记录查询，读到摘要或全文后才给候选，且必须附支持该句的引文；找不到就说找不到。
- **9 个 MCP 工具**，随 `researchzy` 插件提供检索能力。
- **适合什么时候用**：
  - 正式系统综述 / Meta 分析（要 PRISMA 流程图与可复查的排除记录）。
  - 投稿前查参考文献是否真实存在、是否真的支持被引用的那句话。
  - 硕博开题到答辩、问卷与路径模型、临床试验方案一致性检查。
- **注意事项**：
  - **账号只在检索插件上需要**。其余 7 个插件对本地文件工作，装完即用；这也是它与「必须订阅才能用」的工具的区别。
  - **全文来源分层**：Researchzy 自有 PDF 优先，其次开放获取，最后用你自己的出版商 API key。自有库的授权基础仓库里没说清，谨慎对待闭源全文。
  - **41 个全装没必要**，按插件装；`researchzy-evidence` 是这条档案的主角。

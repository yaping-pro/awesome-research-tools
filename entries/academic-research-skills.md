---
slug: "academic-research-skills"
name: "Academic Research Skills（ARS）"
repo: "Imbad0202/academic-research-skills"
category: "submission"
category_label: "投稿与返修"
scenario_key: "simulated-peer-review"
scenario: "我稿子写完了，想**先被一轮严格的模拟评审挑毛病**、按意见改完再投"
license: "CC-BY-NC-4.0"
license_status: "restricted"
license_note: "CC BY-NC 4.0：仅限非商业使用，机构对外的代写/润色服务、商业产品集成都不行；改造后分发需署名。"
install: "作为 Claude Code plugin marketplace 添加后安装 academic-research-skills；Codex 需另装 academic-research-skills-codex"
os: ["any"]
requires: ["Claude Code（已登录）", "可选 Pandoc / LaTeX / Python 3.10+ 用于 DOCX、PDF 与部分校验"]
limits:
  - "CC BY-NC 4.0：非商业许可，商业代写或机构对外服务不可用"
  - "模拟评审是 `NOT_CALIBRATED` 状态，官方明说不能当作期刊录用预测；评审也可能读错你的稿子、附和作者盲区"
  - "「主张 ↔ 来源」的深核默认关闭（`ARS_CLAIM_AUDIT=1` 才开），且其 AI judge 未校准；官方 showcase 自身审计发现 68 条引用里 21 条有问题（2026-03 早期版本）"
  - "Codex 适配是另一个仓库，不是同一份代码直接可用"
claims_checked:
  - claim: "四大模块、30 个智能体"
    verdict: "false"
    evidence: "本地统计：5 个 skill（academic-paper / academic-paper-reviewer / sr-screener / deep-research / academic-pipeline）、16 个 `/ars-*` 命令、47 个 agent 定义文件（按目录：academic-paper 12、deep-research 14、reviewer 7、pipeline 5、sr-screener 4、shared 1、根级 4）"
  - claim: "两轮强制完整性校验，不允许跳过"
    verdict: "true"
    evidence: "README：一次完整运行含两次 integrity check，分别在评审前与定稿前，规则不允许跳过；未通过由用户决定并记录"
  - claim: "自带模拟审稿"
    verdict: "true"
    evidence: "Academic Paper Reviewer v1.11.1：Journal-Fit Reviewer + 3 名动态 reviewer + Devil's Advocate，6 种模式，另有 `/ars-reviewer` 命令"
  - claim: "风格校准：导入过往论文学习用词"
    verdict: "true"
    evidence: "README：可从你提供的样本学习写作声音（learn your writing voice from samples you provide），并标记机器味 prose、按会议要求起草 AI 使用声明"
  - claim: "已适配 Codex"
    verdict: "partial"
    evidence: "README 安装表：Codex CLI 需安装 `academic-research-skills-codex` 版本，非同一仓库"
  - claim: "GitHub 3 万 + star"
    verdict: "true"
    evidence: "61,712★（2026-12-25 查询），帖子低估"
stars: 61712
last_push: "2026-12-24"
status: "active"
verified_by: "steven"
verified_at: "2026-12-25"
related:
  research-paper-lifecycle-skills: "42 个轻量技能覆盖投稿合规与返修手续；要「模拟评审 + 强制完整性校验」的闭环用 ARS"
  paper2rebuttal: "已有审稿意见、要写正式回复，用它；还没投、想先挨一轮评审，用 ARS"
  zlab-ai-paper-checking: "规范体检与清单式自查；ARS 是把评审者角色演出来并逼你改到位"
  aigc-reduce: "ARS 能标记机器味并按会议要求起草 AI 使用声明；真要逐句降机器味仍需它"
  paperdoctor: "论文主张与代码/实验是否对得上，用它；ARS 管的是文稿内部一致与评审往返"
---

# Academic Research Skills（ARS）

**处境**：我稿子写完了，想**先被一轮严格的模拟评审挑毛病**、按意见改完再投

## 交付什么

- **来源**：[`Imbad0202/academic-research-skills`](https://github.com/Imbad0202/academic-research-skills)（CC BY-NC 4.0，**61,712★**，2026-02 建仓、2026-12-24 更新）
- **规模（本地统计）**：5 个 skill、16 个 `/ars-*` 命令、47 个 agent 定义。主力是 `academic-paper` v3.3.1（11 种模式）与 `academic-paper-reviewer` v1.11.1（6 种模式），另有 `sr-screener`（8 种模式，双评审 + 第三人裁决）、`deep-research`、`academic-pipeline`。
- **闭环顺序**：Research → Write → Integrity check → Review → Revise → Re-review → Re-revise → Final integrity check → Finalize → 过程摘要。两轮完整性校验**写死在规则里**，跳不过；不通过由你决定，决定会被记录。
- **模拟评审阵容**：Journal-Fit Reviewer（判断是否对口）+ 3 名按稿子动态生成的领域评审 + Devil's Advocate（无证据不许让步）；改完复审会逐条核对“你说改了的地方，稿子里到底有没有”。
- **风格校准**：用你提供的已发表样本学写作声音；同时标出机器味句子，并可起草符合会议要求（如 IEEE、Nature 系）的 AI 使用声明。
- **输出**：APA 7（默认）/ Chicago / MLA / IEEE / Vancouver；Markdown、DOCX（需 Pandoc）、LaTeX、PDF。
- **适合什么时候用**：
  - 初稿完成、投出去之前，想要一轮“会挑刺且要证据”的评审。
  - 需要强制走完“校验—评审—修改—再校验”的人，防止自己跳过。
- **注意事项**：
  - **CC BY-NC 4.0**：非商业。做代写/润色服务或商业产品集成会违约。
  - **评审未校准**：官方标 `NOT_CALIBRATED`，不能当录用预测；它也会误读稿件。
  - **深核默认关**：`ARS_CLAIM_AUDIT=1` 才逐条判断“引用是否真的支持这句话”，且该判断未校准。
  - **不证明研究真的做过**：官方自己写了，一致编造照样能过完整性检查；方法、数据、可复现性仍要人负责。
  - **Codex 要另装**：`academic-research-skills-codex` 是独立仓库。
  - 用到 Python 时先升 `PyYAML>=6.0.5`（旧版有 CVE-2026-142207）。

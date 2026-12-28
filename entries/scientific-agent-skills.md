---
slug: "scientific-agent-skills"
name: "Scientific Agent Skills（K-Dense）"
repo: "K-Dense-AI/scientific-agent-skills"
category: "domain"
category_label: "领域专用"
scenario_key: "science-skill-library"
scenario: "我想让 AI **直接生图 + 自动挑毛病**，先看几个版本"
license: "MIT"
license_status: "declared"
install: "/plugin 装整库，或单独复制 skills/<name>"
os: ["any"]
requires: ["Python 3.10+（部分 skill）"]
limits:
  - "177 个 skill 全装显著挤占上下文"
  - "README「250,000+ 科学家」为厂商自述"
  - "scientific-schematics 需 OPENROUTER_API_KEY 且产物为位图"
  - "scientific-slides 默认把每页生成整页图片再拼成 PDF；要「可编辑 PPTX」得另走 pptx skill 二次组装，文字与图分开加，需要 OPENROUTER_API_KEY"
claims_checked:
  - claim: "250,000+ 科学家在用"
    verdict: "unverified"
    evidence: "厂商自述，无第三方核验"
stars: 61993
last_push: "2026-12-28"
status: "active"
verified_by: "steven"
verified_at: "2026-12-24"
related:
  alterlab-academic-skills: "学科流程 + eval"
---

# scientific-agent-skills

**处境**：我想让 AI **直接生图 + 自动挑毛病**，先看几个版本

## 交付什么

- **来源**：[`K-Dense-AI/scientific-agent-skills`](https://github.com/K-Dense-AI/scientific-agent-skills)（MIT，**61.3k★**，v2.72.0，arXiv:2609.00065）
- **简介**：目前规模最大的科研 skill 库——**177 个 skill + 100+ 科学数据库**，覆盖生信/基因组、化学信息学与药物发现、蛋白组与质谱、物理/工程/地学、数据分析和科学传播。遵循开放 Agent Skills 标准，带 `plugin.json` 可整库当一个 plugin 装；CI 里有安全扫描与 skill 测试。帖子提到的 `scientific-schematics` 是其中一枚（v1.10）：Nano Banana 2 出 PNG 初稿 → **Gemini 3.7 Flash 按文档类型阈值评审**（论文/学位论文/海报阈值不同）→ 评分不够就重画，**最多两轮**，每次生成与评审日志都落盘。
- **另一枚值得单拎出来的**：`scientific-writing`（v2.3，2026-10-01 复核）——IMRaD 结构、**主张↔证据溯源**、报告规范匹配（CONSORT 2025 / SPIRIT 2025 / PRISMA 2020 / STROBE / STARD-AI / TRIPOD+AI / CARE / ARRIVE 2.0 / SQUIRE 2.0）、作者贡献与 AI 使用声明、**保密闸门**（未发表稿件/审稿材料/PHI 未经授权不得上传外部服务），并配 8 个**离线**自查 CLI（`audit_claims.py`、`check_consistency.py`、`check_references.py`、`lint_manuscript.py`、`scaffold_manuscript.py`、`select_reporting_guidelines.py`、`validate_authorship.py`、`validate_manifest.py`）。它的立场写得很硬：**AI 不是作者，流畅不等于证据**。
- **同门的上游产品仓**：[`k-dense-ai/claude-scientific-writer`](https://github.com/k-dense-ai/claude-scientific-writer)（MIT，2.7k★，`pip install scientific-writer`）是这套东西的前身：26 个 skill 里 **22 个与本库重复**，真正独有的是 `docx` / `pdf` / `pptx` / `xlsx` 四个 Office 文件生成技能，外加一个 CLI 外壳。要「一条命令跑深度检索 + 出 docx/pdf/pptx 成稿」用它；要给已有 Agent 加技能，用本库，别装两套。
- **`scientific-slides` 的实际规矩**（帖子说的「3–4 条短句」可核）：每页 **3–4 个 bullet、每条 4–6 个词**、字号 24–28pt；默认流水线是「先写分镜计划 → 逐页调 Nano Banana Pro 出整页图 → 拼 PDF」，生成后续页时把上一页 `--attach` 进去保持风格一致，引用要求**直接写进生成 prompt**（如 `Include citation: (Author et al., Year)`），因为成图后无法再补。
- **适合什么时候用**：
  - 你要用的库/数据库（Scanpy、RDKit、AlphaFold 类、PubMed、ChEMBL…）大概率在里面有现成 skill，省掉「让 Agent 自己摸 API」的不确定性。
  - 只想要「生图 + 自动评审」这一件事：单独装 `scientific-schematics` 即可，不必装整库。
  - 只想要「按报告规范写 + 投稿前完整性审计」：单独装 `scientific-writing`，它带本地脚本，不需要 API key，也不会把稿子传出去。
- **注意事项**：
  - `scientific-schematics` **需要 `OPENROUTER_API_KEY`**，且产物是**位图 PNG**——科学准确性、分子关系、调控方向仍要人核；要可改字的矢量图请走 `cns-skills` 或 `Scientific-Figure-Design`。
  - README 里「250,000+ 科学家在用」是**厂商自述**，无第三方核验。
  - 177 个 skill 全装会显著挤占检索与上下文，按目录挑（`skills/<name>/SKILL.md` 单独复制同样可用）。
  - 与 `AlterLab-Academic-Skills`（241 个，带逐 skill eval）的区别：这个是**包/数据库的操作手册**路线、规模与社区更大；那个是**学科流程 + 可执行 eval** 路线。

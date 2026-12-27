---
slug: "imozuru"
name: "imozuru"
repo: "MaryCache/imozuru"
category: "literature"
category_label: "文献与调研"
scenario_key: "domain-exploration-from-scratch"
scenario: "我要开题一个陌生领域，连搜什么关键词都不知道，需要**从零开始系统地追踪该领域的所有权威来源、主要学者、核心论文、一次文献**，最后整合成知识地图"
license: "MIT"
license_status: "declared"
install: "Claude Code 插件方式：/plugin marketplace add MaryCache/imozuru；或克隆到 ~/.claude/skills/"
os: ["macOS", "Linux"]
requires: ["Claude Code / Codex / Antigravity", "Python 3.9+（v3.1 学术 DB 功能）", "curl、jq、pdfminer.six（可选，处理 PDF）"]
limits:
  - "依赖 AI 判断「什么是权威来源」，仍可能漏掉隐没的分支文献或非英语权威"
  - "对付费出版的核心论文能力弱于无料 preprint；v3.1 要求用户本人持有机构订阅或个人订阅才能接入（fail-closed 安全模式）"
  - "深度探索（Gear 2-3）时间与 token 成本高（15-45 分钟、6-20 篇原文）；快速了解用 Gear 1（3 分钟、2-6 篇）"
  - "追踪逻辑依赖信息探索学（Bates berrypicking、Ellis、Kuhlthau）的假设，对某些领域（e.g. 完全新兴话题）可能失效"
claims_checked:
  - claim: "支持 6 维问题框架系统探索（R1-R6）"
    verdict: "true"
    evidence: "README 明确列出 6 个问题与对应搜索场景（一次资料、时间序列、基准数据、领域术语、问题记录、二次资料）"
  - claim: "追踪 2 层深度（引用→被引用→作者→链接）"
    verdict: "true"
    evidence: "README section 3.0 强化探索方式：2階層掘りの明示"
  - claim: "v3.1 支持 7 个学术 DB 横断搜索"
    verdict: "true"
    evidence: "README v3.1 section 明确列出 OpenAlex、Crossref、PubMed、Semantic Scholar、arXiv、J-STAGE、CiNii Research"
  - claim: "生成 PRISMA-S 16 项准规范探索记录"
    verdict: "true"
    evidence: "README biblio.py 部分：PRISMA-S 16項に準拠した探索記録"
  - claim: "2000+ 收藏（原 10 月推文 1.5 万收藏），2100+ stars"
    verdict: "true"
    evidence: "GitHub 显示 2,119★；原推文数据来自帖子引用"
stars: 2119
last_push: "2026-12-25"
status: "active"
verified_by: "steven"
verified_at: "2026-12-27"
related:
  citation-snowball: "从**种子论文**开始往下滚引用；这个从**陌生领域零开始**系统探索权威来源"
  literature-review-toolkit: "综述写作工具包；这个是综述**前置调研阶段**的文献发现工具"
  researchzy-academic-skills: "AI 科研工作流套件；imozuru 专注文献溯源这一环"
---

# imozuru

**处境**：我要开题一个陌生领域，连搜什么关键词都不知道，需要从零开始系统地追踪该领域的所有权威来源、主要学者、核心论文、一次文献，最后整合成知识地图

## 交付什么

- **来源**：[`MaryCache/imozuru`](https://github.com/MaryCache/imozuru)（MIT，2,119★，日本开发者，建仓 2026-10-13、最后推送 2026-12-25）。Claude Code Skill，应用信息探索学理论（Bates berrypicking、Ellis 探索行为、Kuhlthau 探索过程）驱动 LLM 完成**从陌生领域零开始的系统文献追踪**。
- **核心特性**：
  - **6 维问题框架**（R1-R6）决定搜索场景（一次资料、时间序列、基准数据、领域术语、问题记录、二次资料），避免"搜词迷茫"。
  - **2 层追踪深度**（引用→被引用→作者→链接），自动沿着参考文献和被引用关系遡源。
  - **多档位探索**（Gear 1-3）：快速了解（3 分钟、2-6 篇）→ 深入探索（15 分钟、6-20 篇）→ 完整审查（45 分钟、15-60 篇）。
  - **知识地图**：自动梳理术语、中心人物、权威媒体，记录探索轨迹与行止。
  - **原始文献追溯**：从二手资料（博客、新闻、综述）一路遡源到原始论文，标记"一次出典"与"行止点"。
  - **学术 DB 横断搜索**（v3.1）：OpenAlex、Crossref、PubMed、Semantic Scholar、arXiv、J-STAGE、CiNii Research 7 源合一，BibTeX/RIS 导出。
  - **PRISMA-S 16 项规范**：生成符合系统综述标准的探索记录。
- **安装**：Claude Code 插件：`/plugin marketplace add MaryCache/imozuru`；或克隆到 `~/.claude/skills/`。
- **使用流程**：
  1. 写出研究问题与 3-6 个核心论点
  2. imozuru 用 6 维框架决定搜索场景，启动两个搜索角色 → 建立领域地图（术语、人、媒体）
  3. 沿着引用、被引用、作者、链接追踪原始文献（2 层深）
  4. 保存原文片段，标记出处与行止
  5. 自动生成详细报告、知识地图、仪表板
- **适合什么时候用**：开题前的"领域初探"、综述文献系统收集、跨学科快速入门。
- **注意事项**：
  - **付费期刊覆盖弱**：无料 preprint（arXiv）能力强，核心付费文献需用户持本人订阅或机构访问权（v3.1 fail-closed 安全模式）。
  - **深度探索成本高**：Gear 2-3 耗时 15-45 分钟、消耗 token 多；快速了解用 Gear 1。
  - **理论依赖**：基于信息探索学假设，完全新兴话题可能失效。
  - **不替代人工阅读**：自动生成的知识地图与原文片段是**证据链接**，你仍需亲读原文判断论点支撑。

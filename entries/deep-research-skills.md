---
slug: "deep-research-skills"
name: "Deep Research Skills"
repo: "Weizhena/Deep-Research-skills"
category: "literature"
category_label: "文献与调研"
scenario_key: "compare-matrix-deep-research"
scenario: "我要对**一批对象做横向对比**（十几款工具/竞品/论文），先自己定好几个对比字段，再逐项深挖，最后汇总成一张带目录的报告，中途还想手动加对象或加字段"
license: "MIT"
license_status: "declared"
install: "Claude Code：cp -r skills/research-en/* ~/.claude/skills/，再 cp agents/web-search-agent.md 与 agents/web-search-modules/ 到 ~/.claude/agents/；OpenCode/Codex 各有一套对应文件（README 有完整命令）"
os: ["macOS", "Linux"]
requires: ["Claude Code / OpenCode / Codex", "Python + pyyaml", "可用的 WebSearch（OpenCode 必须 OPENCODE_ENABLE_EXA=1）"]
limits:
  - "深度调研阶段的质量取决于宿主 WebSearch：OpenCode 不设 OPENCODE_ENABLE_EXA=1 只剩 web fetch，效果明显变弱；Codex 需要 multi_agent 特性"
  - "安装要手动复制 skills 与 agents 到 ~/.claude 或 ~/.codex，Codex 还得改 config.toml 或跑 scripts/install-codex.sh；依赖 pyyaml"
  - "每个 item 起一个独立 subagent 深挖，token 与时间随 item 数线性涨（README 示例 17 个 item）"
  - "只做汇总不做引文核验：报告阶段对不确定的值直接跳过，要核真假引用得另用 cite-verify"
  - "最后推送 2026-08-23（约 4 个月未更新），无 tag / Release"
claims_checked:
  - claim: "5 个命令：/research、/research-add-items、/research-add-fields、/research-deep、/research-report"
    verdict: "true"
    evidence: "skills/research-en/ 下正好对应 5 个 SKILL.md 目录；README 命令表一致"
  - claim: "两阶段：先生成大纲（items + fields），再逐项深挖"
    verdict: "true"
    evidence: "README Phase 1 生成研究清单与字段，Phase 2 对每个 item 并行 agent 深挖，Phase 3 出 report.md"
  - claim: "支持 Claude Code / OpenCode / Codex 三端"
    verdict: "true"
    evidence: "仓库有 skills/research-{en,zh}、skills/research-codex-{en,zh}、agents/web-search-{agent,opencode}.md、agents-codex/web-researcher.toml、scripts/install-codex.sh"
  - claim: "human-in-the-loop：每个阶段可干预，可增补 items/fields"
    verdict: "true"
    evidence: "两个 add 命令专门用于追加对象与字段；SKILL.md 的 allowed-tools 含 AskUserQuestion"
  - claim: "灵感来自 RhinoInsight 论文（arXiv:2511.18743）"
    verdict: "true"
    evidence: "README 顶部引用该论文链接"
  - claim: "2776 stars，MIT"
    verdict: "true"
    evidence: "GitHub API：stargazerCount=2776，license=mit，建仓 2025-12-29，最后推送 2026-08-23"
stars: 2776
last_push: "2026-08-23"
status: "active"
verified_by: "steven"
verified_at: "2026-12-27"
related:
  hyperresearch: "hyperresearch 直接出综述/摸底报告；这个先出**对比矩阵**（items × fields）再逐项深挖，适合横向评测"
  imozuru: "imozuru 从陌生领域零开始溯源；这个从你已知道要对比哪些对象开始"
---

# Deep Research Skills

**处境**：我要对一批对象做横向对比（十几款工具、竞品或论文），先自己定好几个对比字段，再逐项深挖，最后汇总成一张带目录的报告，中途还想手动加对象或加字段

## 交付什么

- **来源**：[`Weizhena/Deep-Research-skills`](https://github.com/Weizhena/Deep-Research-skills)（MIT，2,776★，建仓 2025-12-29、最后推送 2026-08-23）。Claude Code / OpenCode / Codex 三端可用的结构化调研 skill，灵感来自 RhinoInsight（arXiv:2511.18743）。
- **核心思路**：把调研拆成「对象（items）× 字段（fields）」的矩阵——先出一份大纲让你审，再对每个对象起独立 agent 深挖填表，最后汇总成 markdown 报告。人可以在中途随时加对象、加字段。
- **5 个命令**：
  - `/research <主题>`：生成研究大纲（对象清单 + 要收集的字段）
  - `/research-add-items`：往大纲里加更多对象
  - `/research-add-fields`：往大纲里加更多字段
  - `/research-deep`：对每个对象并行起 agent 深挖
  - `/research-report`：把 JSON 结果汇总成 `report.md`（带目录）
- **适用场景**：论文综述摸底、benchmark 对比、技术选型、竞品分析、尽调。
- **安装**：按 README 把 `skills/research-en/*`（或 `-zh`）复制到 `~/.claude/skills/`，再复制 `agents/web-search-agent.md` 和 `agents/web-search-modules/` 到 `~/.claude/agents/`；`pip install pyyaml`。OpenCode/Codex 有各自的一套文件，Codex 可用 `scripts/install-codex.sh` 自动改 `config.toml`。
- **注意**：
  - **OpenCode 必须设 `OPENCODE_ENABLE_EXA=1`**，否则没有 websearch 只有 web fetch，深挖质量明显下降。
  - **依赖宿主的 WebSearch 工具**；Codex 需要在 `config.toml` 打开 `multi_agent`。
  - **不核验引文真伪**——报告阶段对不确定的值直接跳过；要查 DOI 配假标题这类编造，另用 `cite-verify`。
  - **成本随对象数线性增长**（每个 item 一个 subagent）。
  - **约 4 个月未更新**（最后推送 2026-08-23），无 tag / Release。

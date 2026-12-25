---
slug: "research-loop-skills"
name: "Research Loop Skills"
repo: "wrencanfly/research-loop-skills"
category: "autonomy"
category_label: "全自动科研"
scenario_key: "bounded-evidence-loop"
scenario: "我有一个会影响决策的研究问题，想让 Agent **有边界地找证据、做必要检查，并留下可复查的过程记录**"
license: "MIT"
license_status: "declared"
install: "Claude Code：把 skills/* 复制到 ~/.claude/skills/；其他 Agent：克隆仓库并让 Agent 读取 skills/research-loop/SKILL.md"
os: ["any"]
requires: ["Python 3.9+（可选结构化记录校验器；标准库，无额外依赖）", "可访问的研究资料/检索或计算工具由使用者的 Agent 提供"]
limits:
  - "附带的校验器只检查记录结构、引用路径、预算字段和结案条件；不判断科学真伪、来源可信度，也不强制实时花费上限"
  - "作者明确没有测量真实研究质量、节省时间、成本效果、跨领域或跨模型表现；随附示例是小型合成/虚构任务，不是 benchmark"
  - "七个 skill 需一起复制，编排 skill 会引用同级目录；不同 Agent 客户端的加载兼容性未穷尽验证"
  - "受 Anthropic 研究报告启发，但作者明确说明工作流是自己的设计提案，未由该研究验证，也不隶属 Anthropic"
claims_checked:
  - claim: "七个可组合的 Agent Skills，覆盖研究问题界定到结论交付"
    verdict: "true"
    evidence: "README 七技能表及 skills/ 目录：research-loop、research-frame、research-evidence、research-hypothesize、research-execute、research-verify、research-synthesize；流程可从当前证据缺口进入，不强制逐阶段走完"
  - claim: "附带零依赖 Python 校验器与测试"
    verdict: "true"
    evidence: "README Optional structured records：Python 3.9+ standard library only；scripts/research_run.py；tests/test_research_run.py；validation.md 记载 14 项测试通过（2026-11-07）"
  - claim: "能验证研究结论是否科学正确"
    verdict: "false"
    evidence: "README Honest scope 明确校验器不判断 scientific truth / source credibility；docs/validation.md 明确无真实质量与跨模型效果测量"
  - claim: "Anthropic 研究验证了本工作流有效"
    verdict: "false"
    evidence: "README 与 docs/source-notes.md 明确：Anthropic 报告只是灵感来源；此工作流为作者提出的设计，未被该研究验证、无官方关联"
stars: 162
last_push: "2026-11-08"
status: "active"
verified_by: "steven"
verified_at: "2026-12-25"
related:
  academic-research-skills: "学术论文从调研到模拟评审、写作的专用流水线；Research Loop 面向任意领域的有界研究问题，MIT 且不测评研究质量"
  taste-amplifier: "聚焦多种解释的定性比较与下一步实验；Research Loop 覆盖更广的证据搜集、执行、校验和决策交接"
  hyperresearch: "要快速跨库生成综述/摸底报告用它；要留下可重跑检查、证据映射与停止规则用 Research Loop"
---

# Research Loop Skills

**处境**：我有一个会影响决策的研究问题，想让 Agent **有边界地找证据、做必要检查，并留下可复查的过程记录**

## 交付什么

- **来源**：[`wrencanfly/research-loop-skills`](https://github.com/wrencanfly/research-loop-skills)（MIT，162★，2026-11-08 最后推送）。7 个便携 Markdown skill + 一个零依赖 Python 记录校验器；Python 不是运行 skill 的必需条件，只在要结构化 run records 时使用。
- **不是七步流水线**：`research-loop` 先判断当前瓶颈，允许从 evidence、hypothesis、execute 或 verify 任一阶段开始；简单事实查找可以跳过假说生成。默认有界 pass 最多三轮实质检索/测试，预算耗尽或下一步不太可能改变答案时停止。
- **过程记录**：`plan.md`（问题、范围、证据标准、停止规则）、`evidence-map.md`（主张→来源/定位→支持或反驳）、`checks.md`（实际执行与未执行的检查）、`decision-brief.md`（答案、不确定性、下一步与停止原因），可选 `run.json` 供脚本检查。
- **适合什么时候用**：
  - 一个重要问题横跨资料阅读、核验和小型分析，想让 Agent 知道何时该查、何时该停。
  - 需要把来源、失败尝试、反证和未解决项交给下一位研究者，而不是只留下结论段落。
  - 已有分析需要独立验证，想用 `research-verify` 单独跑，不需要全套工作流。
- **注意事项**：
  - **脚本检查的是台账，不是科学**：run record 引用存在，不等于引用支持论点；预算字段填写，不等于工具真的被限额。研究判断仍需查看原始资料与实际计算。
  - **作者对效果的边界说得很清楚**：目前没有真实研究质量、节省时间、跨领域/跨模型效果的测量；两个例子（一个虚构的团队 rollout 决策、一个小型确定性查找）用于展示记录方式，不是性能基准。
  - **不是文献检索引擎**：没有自带论文数据库或搜索后端；检索/计算能力来自你的 Agent 和环境。它规范的是研究过程和证据交接。
  - **启发来源不是背书**：项目参考 Anthropic 关于研究者如何使用 Claude 的报告，但其作者明确声明这套工作流是自己的工程提案，未经那项研究验证，也不与 Anthropic 关联。
  - Claude Code 安装需要把七个 skill 文件夹一起放到 `~/.claude/skills/`；其他客户端虽遵循 Agent Skills Markdown 格式，作者没有穷尽验证各客户端加载行为。

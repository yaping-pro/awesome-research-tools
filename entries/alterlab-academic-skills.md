---
slug: "alterlab-academic-skills"
name: "AlterLab Academic Skills"
repo: "AlterLab-IEU/AlterLab-Academic-Skills"
category: "domain"
category_label: "领域专用"
scenario_key: "discipline-toolkit"
scenario: "我要做空间转录组/单细胞/化学信息学这类具体分析，不想自己拼库"
license: "MIT"
license_status: "declared"
install: "/plugin marketplace add AlterLab-IEU/AlterLab-Academic-Skills 后装单个领域"
os: ["any"]
requires: ["uv", "Python >= 3.12"]
limits:
  - "241 个 skill 全装会挤占上下文，按领域装"
  - "广不等于深，用前看 evals 与 last_updated"
claims_checked: []
stars: 108
last_push: "2026-12-16"
status: "active"
verified_by: "steven"
verified_at: "2026-12-23"
related:
  scientific-agent-skills: "177 skill 的库手册路线"
---

# AlterLab-Academic-Skills

**处境**：我要做空间转录组/单细胞/化学信息学这类具体分析，不想自己拼库

## 交付什么

- **来源**：[`AlterLab-IEU/AlterLab-Academic-Skills`](https://github.com/AlterLab-IEU/AlterLab-Academic-Skills)（MIT，106★，2026-12-16 仍在更新）
- **简介**：一个**大库**——**241 个 skill 分布在 18 个研究领域**（生信、化学信息学、临床、数据科学、数据库、社科、可视化、写作、工作流等），每个 skill 自带 `evals/`（仓库里 606 个 eval 文件），另有引用核验器、research→write→review 流水线与 7 个多 Agent 工作流。帖子提到的 `alterlab-squidpy-spatial` 是其中一枚，质量可作为整库的代表：SKILL.md 里写明版本（squidpy 1.8.x / spatialdata ≥ 0.7.2）、**按平台路由**（Visium 走 `coord_type='grid'`，Xenium/MERFISH 走 `generic`/Delaunay）、还专门列了 **Does NOT Trigger** 表——非空间 QC 交给 `alterlab-scanpy`、解卷积交给 `alterlab-scvi-tools`，不越界乱做。
- **适合什么时候用**：
  - 你要做的分析有成熟库（Squidpy/Scanpy/scvi-tools），但不想自己记 API 与平台差异——让 skill 去调真实计算库，并产出可复现脚本。
  - 想按领域成批装：`/plugin marketplace add AlterLab-IEU/AlterLab-Academic-Skills` 后 `install alterlab-essentials`（起步集）或单个领域。
- **注意事项**：
  - **别整库装**：241 个 skill 全量塞进上下文没有收益，装 `essentials` 加你需要的领域即可；`turkish-academia`、`faculty-life` 这类与你无关的领域直接跳过。
  - 依赖自包含（`uv run python`，Python ≥ 3.12），无需 API key；但真正跑空间分析仍要吃本机算力与公开数据下载。
  - 与 `research-paper-lifecycle-skills` 的区别：那个是 42 个围绕**论文生命周期**的 skill；这个横跨 **18 个学科**、每个带可执行 eval，定位是「学科工具箱」。与 `ToolUniverse`/`biomcp` 的区别：那两个是**工具执行层**（MCP/CLI 调数据库），这个是**指令层**（教 Agent 怎么用库、别越界）。
  - 106★ 的库能维护 241 个 skill 并逐个配 eval，工程纪律罕见；但**广不等于深**，用具体 skill 前先看它的 `evals/` 与 `last_updated`。

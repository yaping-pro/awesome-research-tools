---
slug: "slicer-skill"
name: "Slicer Skill"
repo: "pieper/slicer-skill"
category: "domain"
category_label: "领域专用"
scenario_key: "medical-imaging-programming"
scenario: "我写 3D Slicer / 医学影像处理代码"
license: "Apache-2.0"
license_status: "declared"
install: "./setup.sh 选 full / lightweight / web 模式"
os: ["any"]
requires: ["Fiji 无需", "约 1–15 GB 索引空间"]
limits:
  - "必须先跑 setup.sh 建索引，full 约 15 GB"
  - "GitHub/Discourse 只读，不能代发帖"
claims_checked: []
stars: 54
last_push: "2026-11-28"
status: "active"
verified_by: "steven"
verified_at: "2026-12-23"
related:
  fiji-skill: "2D 显微图像分析"
---

# slicer-skill

**处境**：我写 3D Slicer / 医学影像处理代码

## 交付什么

- **来源**：[`pieper/slicer-skill`](https://github.com/pieper/slicer-skill)（3D Slicer 核心开发者 Steve Pieper / Isomics，Apache-2.0）
- **简介**：为 AI Agent 提供 **3D Slicer 编程与使用**的检索底座。`SKILL.md` 规定工作流，`setup.sh` 按模式克隆 Slicer 源码、ExtensionsIndex、Discourse 论坛存档镜像、NA-MIC Project Week 教程、SuperBuild 依赖（VTK/ITK/CTK）以及 CodingChats 会话记录；Agent 用 `git grep` / BM25 / 向量索引在这些真实材料上检索，避免虚构 API。同时附带两个 MCP：`slicer-mcp-server.py`（贴在运行中 Slicer 的 Python 控制台里，暴露 `list_nodes`、`execute_python`、`screenshot`、`load_sample_data`，默认 `http://localhost:2026/mcp`）与静态索引检索 MCP。
- **三种克隆模式**：`full`（~15 GB，源码+全部 200+ 扩展+依赖+论坛存档）、`lightweight`（~1 GB，源码+扩展索引元数据）、`web`（不落盘，走 GitHub/Discourse API）。索引分三档：`none` / `bm25`（~65 MB，适合精确符号与路径）/ `hybrid`（~300 MB，加 MiniLM 向量，后台约 20 分钟建完）。
- **适合什么时候用**：
  - 写**批量处理工作流**（如肿瘤体积统计、分割结果导出、DICOM 批量转换）前，让 Agent 先对齐真实 API 与论坛里的既有解法。
  - 神经外科/骨科/放射组学/影像组学方向的 MRML 场景图、分割、体渲染、C++ 模块与扩展开发问题。
  - 不想本地落盘时也可直接用浏览器搜索版：https://pieper.github.io/slicer-skill/ （论坛+源码，索引每日重建，纯前端检索）。
- **不适合 / 注意事项**：
  - 首次使用需在 `slicer-skill` 目录内跑 `./setup.sh` 选模式，本合集只保留浅克隆，**不含**那 15 GB 依赖与扩展；`web` 模式免安装但受 API 速率限制（`gh` 已认证 5000 次/小时，未认证 60 次/小时）。
  - 面向**编程/使用问题**，不是论文写作或图表技能；统计数据图仍走 `matplotlib` / `seaborn`。
  - `SKILL.md` 硬约束：GitHub 与 Discourse 通道**仅可读**，未经逐条明确授权不得以用户名义发评论、建 issue 或回复论坛。
  - 不涉及患者数据上传；连接真实 Slicer 的 MCP 需用户同意后再配置。

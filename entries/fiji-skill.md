---
slug: "fiji-skill"
name: "Fiji Skill"
repo: "YusukeKimata-Moo/fiji-skill"
category: "domain"
category_label: "领域专用"
scenario_key: "imagej-analysis"
scenario: "我有一堆**荧光/显微图像**要计数、定量、分割"
license: "MIT"
license_status: "declared"
install: "装 Fiji + Fiji-Macro-Bridge 插件，把 skill 放入 skills 目录"
os: ["any"]
requires: ["Fiji/ImageJ"]
limits:
  - "get_image_content 只截当前图，不截整窗"
  - "改图前必须人工确认方案"
  - "53★ 小项目，批量分析前先小样本验证"
claims_checked:
  - claim: "四个工具 launch_fiji/run_macro/get_results/get_image_content"
    verdict: "true"
    evidence: "SKILL.md 与 references/bridge-workflow.md"
stars: 55
last_push: "2026-12-15"
status: "active"
verified_by: "steven"
verified_at: "2026-12-23"
related:
  slicer-skill: "3D 医学影像"
---

# fiji-skill

**处境**：我有一堆**荧光/显微图像**要计数、定量、分割

## 交付什么

- **来源**：[`YusukeKimata-Moo/fiji-skill`](https://github.com/YusukeKimata-Moo/fiji-skill)（MIT，53★，2026-12-15 仍在更新）
- **简介**：让 Agent **操作 Fiji/ImageJ** 的 skill，配合 **Fiji-Macro-Bridge** 插件（上游 `kusumotok/Fiji-Macro-Bridge`）暴露 4 个工具：`launch_fiji`、`run_macro`（IJ1 宏）、`get_results`（读整张 Results Table）、`get_image_content`（当前图预览，含 ROI 与 overlay）。核心是 **Operating Rule**：**能用 Fiji 原生命令/插件就绝不自己写像素处理代码**；任何会改图、建 ROI、写 Results、开/关图、存盘的动作，**必须先提出方案并等你批准**（方案要写明作用图像、命令、参数、预期输出、改的是工作副本还是原图）。配 9 份 reference（阈值分割、ROI 与测量、滤波去背景、栈与超栈、配准与共定位、批处理文件 IO、原生命令策略…）。
- **适合什么时候用**：
  - 几百张免疫荧光图要统一条件做背景扣除、细胞计数、荧光定量——你把标准定好，它按同一套参数批量跑。
  - 需要可复现的显微图像分析：所有操作都落成 Fiji 宏与参数表，而不是“模型看图猜数”。
- **注意事项**：
  - **需要本机装 Fiji + Fiji-Macro-Bridge 插件**，并确认 4 个工具可用；仓库自带一套用 Fiji 原版 HeLa 示例图的连通性测试，先跑那个再动你的数据。
  - `get_image_content` **只截当前图像，不截整个 Fiji 窗口**；`get_results` 读全表，判断新结果要看行数增量而不是先清空旧数据。
  - 53★ 的小项目，但文档与护栏写得比很多大仓细；真跑批量分析前，先用 3–5 张图验证阈值与分割结果，再放大到全量。
  - 与 `slicer-skill`（3D Slicer 医学影像）、`cellprofiler`（K-Dense 库里）的分工：这个走 **Fiji/ImageJ 生态**，适合 2D 荧光与常规形态学测量。

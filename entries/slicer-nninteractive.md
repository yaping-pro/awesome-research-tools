---
slug: "slicer-nninteractive"
name: "SlicerNNInteractive"
repo: "coendevente/SlicerNNInteractive"
category: "domain"
category_label: "领域专用"
scenario_key: "interactive-medical-segmentation"
scenario: "我在 3D Slicer 里要**把 CT/MRI 里的器官或病灶分割出来**：鼠标点几下、画一笔、拉个框就出 3D 分割，不满意再用正/负提示改；还想让 Claude Code / Codex 直接看影像帮我放提示"
license: "Apache-2.0"
license_status: "declared"
install: "3D Slicer → Extensions Manager → 搜索 nnInteractive 安装；或开发者模式用 Extension Wizard 加载 slicer_plugin 目录"
os: ["macOS", "Linux", "Windows"]
requires: ["3D Slicer", "Local 模式：NVIDIA GPU + 10 GB 显存（建议）、PyTorch 与驱动匹配", "Remote 模式：nninteractive-server（可跑在别的 GPU 机器或 Docker 上）", "Agent 模块：Claude 或 Codex 已在本机登录过"]
limits:
  - "**模型权重是 CC BY-NC-SA 4.0（非商用）**，代码才 Apache-2.0；商用要单独确认授权"
  - "Local 模式要 NVIDIA GPU（建议 10 GB 显存），CPU 也能跑但极慢；PyTorch 的 CUDA 版本要和驱动配，配错会退化成 CPU"
  - "系统装了别的 cuDNN 时可能报 `CUDNN_STATUS_SUBLIBRARY_VERSION_MISMATCH`：要么在 Slicer 里装匹配的 torch，要么改走 Remote"
  - "**Agent 模块会把影像切片渲染、尺寸/间距/强度统计、对象名和你的消息发给 LLM provider**（Anthropic / OpenAI）；患者数据须确认允许外传，否则用本地开源模型或别用"
  - "只做交互式分割：定位病灶、分型、定量分析不在范围内；要写 Slicer 脚本另看 slicer-skill"
claims_checked:
  - claim: "在 3D Slicer 里用点、框、涂鸦、套索四种提示做交互式 3D 分割"
    verdict: "true"
    evidence: "README Usage 与快捷键表：Point (P)、Bounding Box (B)、Scribble (S)、Lasso (L)；支持正/负提示与 Ctrl+Z 撤销"
  - claim: "支持 Local（Slicer 内跑 PyTorch）和 Remote（nninteractive-server）两种推理模式，可随时切换"
    verdict: "true"
    evidence: "README Compute modes：Full 装 nnInteractive + PyTorch 走 Local；Client only 装 nninteractive-client 走 Remote；Configuration 标签里切"
  - claim: "带 nnInteractive Agent：用自然语言让 Claude Code / Codex 自动放提示并纠错"
    verdict: "true"
    evidence: "README 的 nnInteractive Agent 一节：模块通过 nninteractive-agent 服务把文本请求交给 Claude/Codex，agent 放置 prompt 并检查结果"
  - claim: "插件锁定 nnInteractive 2.5.1 ≤ 版本 < 3.0.0"
    verdict: "true"
    evidence: "README 明确写了上下界原因（API 兼容）"
  - claim: "有回归测试：SlicerNNInteractiveSegmentationTest 对比参考分割"
    verdict: "true"
    evidence: "README Testing 一节：用 Sample Data 的 MRBrainTumor2，支持本地或服务端跑"
  - claim: "175 stars，Apache-2.0，论文 arXiv:2504.07991"
    verdict: "true"
    evidence: "GitHub API：stargazerCount=175，license=apache-2.0，建仓 2025-03-10，最后推送 2026-11-25；README 引用 arXiv:2504.07991"
stars: 181
last_push: "2026-11-25"
status: "active"
verified_by: "steven"
verified_at: "2026-12-27"
related:
  slicer-skill: "slicer-skill 是写 3D Slicer 代码的检索底座；这个是直接用的 Slicer 扩展（nnInteractive 的分割界面）"
  fiji-skill: "fiji-skill 管荧光/显微图像；这个管 CT/MRI 的 3D 交互分割"
---

# SlicerNNInteractive

**处境**：我在 3D Slicer 里要把 CT/MRI 里的器官或病灶分割出来，鼠标点几下就出 3D 分割，还能让 Claude Code / Codex 看影像自动放提示

## 交付什么

- **来源**：[`coendevente/SlicerNNInteractive`](https://github.com/coendevente/SlicerNNInteractive)（Apache-2.0，175★，建仓 2025-03-10、最后推送 2026-11-25）。把 MIC-DKFZ 的 [nnInteractive](https://github.com/MIC-DKFZ/nnInteractive) 接进 3D Slicer 的扩展，配套论文 arXiv:2504.07991。
- **交互式分割**：点（P）、框（B）、涂鸦（S）、套索（L）四种提示；正/负提示可以反复修正，`Ctrl+Z` 撤销上一次交互；支持编辑已有分割、Masking（阈值/可编辑区域）、多个 segment。
- **两种推理模式**：
  - **Local**：在 Slicer 的 Python 里直接跑 PyTorch + nnInteractive（要 NVIDIA GPU，建议 10 GB 显存）
  - **Remote**：Slicer 只装无 torch 的 `nninteractive-client`，连 `nninteractive-server`（支持 Docker 部署）
- **nnInteractive Agent 模块**：用自然语言描述要分割什么（比如 "segment every rib individually"），由 Claude Code 或 Codex 自动放提示、检查结果、纠错；也可以连自己起的 `nninteractive-agent-web`。
- **安装**：3D Slicer → Extensions Manager → 搜索 nnInteractive；开发用 Extension Wizard 加载 `slicer_plugin`。第一次打开会弹窗让你选 Full（本地+远程）或 Client only（仅远程），不会后台偷偷装包。

## 注意事项

- **模型权重 CC BY-NC-SA 4.0（非商用）**，代码是 Apache-2.0；商用要单独确认授权。
- **Local 模式要 GPU**：无 GPU 会退到 CPU，慢到不可用；PyTorch 的 CUDA 版本要和驱动匹配。
- **系统 cuDNN 冲突**：装了系统级 cuDNN 可能报 `CUDNN_STATUS_SUBLIBRARY_VERSION_MISMATCH`，在 Slicer 内装匹配 torch 或改走 Remote。
- **数据外发**：Agent 模块会把影像切片渲染、尺寸/间距/强度统计、对象名和你的消息发给 LLM provider；患者数据先确认合规，或换本地模型。
- **只做分割**：定位、分型、定量分析不在范围；要写 Slicer 脚本用 `slicer-skill`。

---
slug: "nofake"
name: "NoFake"
repo: "LagouSage/NoFake"
category: "audit"
category_label: "自查与核验"
scenario_key: "research-fraud-data-image-detection"
scenario: "我的论文投稿前要**检测数据表是否有复制、拼凑、随机数伪装的痕迹，以及图片是否在论文内或跨论文被重复使用**，特别是医学、生命科学领域"
license: "MIT"
license_status: "declared"
install: "Codex 或 Claude Code：直接发链接 https://github.com/LagouSage/NoFake；或 git clone 后 sh scripts/setup.sh（macOS/Linux）或 powershell.exe -NoProfile -ExecutionPolicy RemoteSigned -File .\\scripts\\setup.ps1（Windows）"
os: ["macOS", "Linux", "Windows"]
requires: ["Python 3.13+（脚本自动下载 uv 管理）", "curl、openssl、tar（系统自带或 setup 自动装）", "Codex / Claude Code 等能调本地命令的 AI 助手"]
limits:
  - "主要面向**医学、生命科学论文**，其他学科（物理、化学、工程）的检测规则可能不完全适配"
  - "依赖**公开的原始数据和补充材料**；若论文无开源表格或所有图都是光栅无源文件，检测能力受限"
  - "图像检测局限于**可见的复用痕迹**（像素相似度、几何变换）；无法从理论层面判断实验设计是否合理"
  - "数据分析检测本地完成，但获取论文和补充材料需网络访问；机构或个人使用需自行考虑涉及论文的隐私和学术伦理"
claims_checked:
  - claim: "支持表格数据的精确复算（整列加减、倍数放大、复制微调、跨表拼凑、随机数识别）"
    verdict: "true"
    evidence: "README section 1 明确列出五种手工加工手法与随机数序列识别；演示实例展示 975 对读数完全一致的检测"
  - claim: "支持图像复用检测（单图内部、同文不同图、跨论文）且抗干扰（裁切、旋转、镜像、调色）"
    verdict: "true"
    evidence: "README section 2 明确说明图像特征配准与像素级比对；示例用灰度相关系数 0.9977 检出 Western blot 泳道复用"
  - claim: "支持单篇精读和批量 PI 核查"
    verdict: "true"
    evidence: "README section 怎么用 列出三大场景（单篇、PI 批量、未发表材料）"
  - claim: "生成 PubPeer 评论草稿和中英文证据海报"
    verdict: "true"
    evidence: "README section 顺手全包的事 明确提及；示例给出三份完整草稿"
  - claim: "零编程上手、AI 一键安装"
    verdict: "true"
    evidence: "README section 怎么上手 明确说明发链接即可；setup 脚本全自动"
stars: 202
last_push: "2026-12-25"
status: "active"
verified_by: "steven"
verified_at: "2026-12-27"
related:
  cite-verify: "检查引文真伪（DOI-标题匹配）；这个检查**原始数据和图像**的真伪"
  p-accept: "模拟评审评分；这个聚焦**具体数据造假检测**"
  zlab-ai-paper-checking: "AI 论文自查（文风、格式、逻辑）；这个聚焦**数据和图像物理痕迹**"
---

# NoFake

**处境**：我的论文投稿前要检测数据表是否有复制、拼凑、随机数伪装的痕迹，以及图片是否在论文内或跨论文被重复使用，特别是医学、生命科学领域

## 交付什么

- **来源**：[`LagouSage/NoFake`](https://github.com/LagouSage/NoFake)（MIT，101★，建仓 2026-12-21、推送 2026-12-25）。由医学生开发的**学术打假工作流**，支持 Codex / Claude Code 等 AI 助手。核心思路：脏活交给本地 Python（逐格精确复算），读论文和推进交给 AI（避免瞎编）。
- **检测能力**：
  - **表格数据异常**：手工加工（整列加减同一常数、按倍数放大、复制后微调、整列倒序、跨表拼凑）、随机数伪装（逐行对照 NumPy/R/MATLAB/Python/Stata/Excel 随机数序列）、随机公式残留。
  - **图像重复**：单图内部复用、同文不同图复用、跨论文复用；抗干扰能力强（裁切、旋转、镜像、缩放、调色）；像素级配准（灰度相关系数判定）。
  - **表辅助**：自动收集公开论文、补充材料与原始表格；重算均值/SD/SEM/P 值；整理证据与生成 PubPeer 评论草稿。
- **安装**：极简——直接给 Codex / Claude Code 发 `https://github.com/LagouSage/NoFake`；或本地 `sh scripts/setup.sh`（macOS/Linux）/ `powershell.exe -NoProfile -ExecutionPolicy RemoteSigned -File .\scripts\setup.ps1`（Windows）。脚本自动下载 uv、管理 Python、装依赖、跑演示。
- **使用场景**：
  - **单篇精读**：DOI/标题/链接 → AI 自动收集公开材料 → 本地逐表逐图扫 → 中文调查报告 + 证据海报 + PubPeer 草稿
  - **批量 PI 核查**：确认课题组身份 → 整理近年代表论文 → 分批核查 + 跨论文交叉比对
  - **未发表材料自查**：本地稿件放进 `workspace/inbox/` → 纯本地扫（不外传）→ 列出错漏、重复、统计问题
- **实际效果**：示例用这套流程核查 Bersuker 等 2019 年 Nature 论文（铁死亡 FSP1），挖出：975 对读数逐格相同（两株不同细胞却用了对照组）、34 个数值逐行一致却标三星显著性、Western blot 泳道明知重用却换了抗体标。
- **注意事项**：
  - **学科限制**：主要为医学、生命科学设计；其他学科可试但规则可能不完全适配。
  - **数据依赖**：需要公开的原始表格和补充材料；若全是光栅图、无源数据，检测受限。
  - **理论边界**：本地检测物理痕迹（数值重复、图像像素匹配），不能从理论判断实验设计合理性——合理原因（共享对照、单位换算、已披露模拟）仍需人工读原文核实。
  - **使用伦理**：所有原件、结果、草稿默认本地保存不自动发帖；若使用云端 AI 助手核对未发表稿件，需确认平台已关闭训练与数据留存。

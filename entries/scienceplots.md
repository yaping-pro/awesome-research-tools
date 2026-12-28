---
slug: "scienceplots"
name: "SciencePlots"
repo: "garrettj403/SciencePlots"
category: "figures"
category_label: "画图"
scenario_key: "matplotlib-journal-style-preset"
scenario: "我用 matplotlib 画图，要**快速应用 IEEE/Nature/Science 等顶刊的风格规范**（字号、栏宽、色彩、无衬线字体、黑白打印友好），不想手动调参"
license: "MIT"
license_status: "declared"
install: "pip install scienceplots 或 conda install -c conda-forge scienceplots；import scienceplots; plt.style.use('science')"
os: ["macOS", "Linux", "Windows"]
requires: ["Python 3.6+", "matplotlib", "LaTeX（用于矢量文本渲染）", "CJK 字体（可选，用中文标注）"]
limits:
  - "依赖 LaTeX 完整安装；未装 LaTeX 或配置不当会导致矢量渲染失败，退化为 raster 低分辨率"
  - "CJK 字体需手动装，否则中日韩标注会出方框；字体选择在 FAQ 中有清单"
  - "只提供风格预设，图形布局和配色方案固定；需要自定义高度复杂的复合图须手改 .mplstyle 文件"
  - "2026-06-23 后无新更新（半年左右），新期刊规范可能未同步"
claims_checked:
  - claim: "支持 IEEE、Nature、Science、ScienceFigure 等期刊风格"
    verdict: "true"
    evidence: "README Gallery 明确列出 science、ieee、nature、science+notebook 等组合；Wiki 展示实际渲染对比"
  - claim: "9000+ stars，8 年持续维护"
    verdict: "true"
    evidence: "GitHub 显示 9,557★，建仓 2018-08-13，最后推送 2026-06-23"
  - claim: "支持中文、日文、韩文、俄文、土耳其文等 CJK 和多语言"
    verdict: "true"
    evidence: "README 明确列出支持列表与 CJK 安装指南；Gallery 有多语言样例"
  - claim: "黑白打印友好、符合无障碍访问"
    verdict: "partial"
    evidence: "IEEE 风格文档强调黑白打印支持；但无显式色盲友好声明，需自查"
stars: 9575
last_push: "2026-06-23"
status: "active"
verified_by: "steven"
verified_at: "2026-12-27"
related:
  cns-skills: "聚焦**复合图形布局与数据高信息密度**，AI 对话式改图；这个聚焦**单张图风格一键应用**"
  academic-figure-skill: "29 种图型 + 四轮审稿人 QA + Nature/Science 配色规范；这个是 matplotlib 预设风格包，轻量补充"
---

# SciencePlots

**处境**：我用 matplotlib 画图，要快速应用 IEEE/Nature/Science 等顶刊的风格规范（字号、栏宽、色彩、无衬线字体、黑白打印友好），不想手动调参

## 交付什么

- **来源**：[`garrettj403/SciencePlots`](https://github.com/garrettj403/SciencePlots)（MIT，9,557★，8 年持续维护，建仓 2018-08、最后推送 2026-06-23）。Matplotlib 官方认可的开源风格包，已登陆 PyPI 与 conda-forge。
- **核心特性**：预置 15+ 种期刊/会议风格（IEEE、Nature、Science、CVPR、ICML 等），一行代码切换；支持风格叠加（`science + ieee` 自动处理栏宽与字号冲突）；内置黑白打印、CJK 多语言、高 DPI 矢量导出。
- **安装**：`pip install SciencePlots` 或 `conda install -c conda-forge scienceplots`；v2.0.0+ 需要 `import scienceplots` 再用 `plt.style.use('science')`。
- **使用**：一行 `plt.style.use('science')` 在 matplotlib 脚本顶部，图形自动适配期刊要求（字号 8-9pt、单栏宽、无 RGB 彩色、衬线字体换无衬线）。
- **支持期刊**：IEEE Transactions、Nature、Science、CVPR、ICML、NeurIPS、以及通用 `science` 底座（可叠加 `notebook`、`retro`、`vibrant` 等风格）。
- **多语言**：内置简体中文、繁体中文、日文、韩文、俄文、土耳其文字体支持；CJK 字体需单独安装（见 Wiki FAQ）。
- **适合什么时候用**：快速出图时用这个，风格秒到；如果要调整布局、改数据密度、AI 对话式迭代改图，改用 `cns-figure-skill` 或 `academic-figure-skill`。
- **注意事项**：
  - **必须装 LaTeX**：矢量文本渲染依赖 LaTeX engine；未装或配置缺失导致退化为 raster。
  - **CJK 字体手装**：中日韩标注前先装指定字体，否则方框。
  - **风格固定**：预设方案无法微调；需要魔改参数要编辑 `.mplstyle` 文件。
  - **约半年无更新**：最后推送 2026-06-23，新期刊规范（2026 下半年的会议 CFP 更新等）可能未同步。

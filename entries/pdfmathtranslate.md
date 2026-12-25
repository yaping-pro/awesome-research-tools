---
slug: "pdfmathtranslate"
name: "PDFMathTranslate / BabelDOC"
repo: "PDFMathTranslate/PDFMathTranslate"
category: "domain"
category_label: "领域专用"
scenario_key: "layout-preserving-paper-translation"
scenario: "我有一篇公式多、双栏排版复杂的外文论文，想读译文，同时尽量保留原 PDF 的版式"
license: "AGPL-3.0"
license_status: "declared"
install: "当前 1.x：uv/pip 安装 pdf2zh；Windows 可用 EXE，亦可 Docker。官方 2.x 已迁至 PDFMathTranslate/PDFMathTranslate-next（包名 pdf2zh-next）"
os: ["macOS", "Linux", "Windows"]
requires: ["Python 3.10+ 或官方平台安装包", "翻译服务 API（可选 Ollama 等本地服务）", "首次运行需下载布局识别模型"]
limits:
  - "PDF 排版保留是尽量而非逐像素保证；复杂表格、公式、扫描页、双栏混排仍需人工对照原文，译文不能代替原论文"
  - "默认第三方翻译服务会把文本发送给服务商；未发表稿、患者资料或敏感文件先确认服务条款，或配置本地翻译模型并确认实际请求不出本机"
  - "仓库为 AGPL-3.0；将其改造后作为网络服务提供时有源码提供义务，商用集成前需评估许可证"
  - "上游已分为两个仓库：原仓 v1.9.12（39k★，2026-12 仍维护）；官方 v2.x 在 PDFMathTranslate-next（884★，AGPL-3.0）。看清包名与文档版本，勿把两个版本的安装步骤混用"
  - "Zotero 集成是第三方插件，不是核心仓库自带功能；部分在线 Demo 由第三方托管，不适合敏感论文"
claims_checked:
  - claim: "为科研 PDF 翻译，尽量保留公式、图表、目录与注释，并输出译文或双语 PDF"
    verdict: "true"
    evidence: "原仓 README 功能说明与双语输出说明；官方 v2 仓 README 说明其基于 BabelDOC，提供 CLI、WebUI、Docker"
  - claim: "支持 OpenAI、DeepL、Google、Ollama 等翻译后端"
    verdict: "true"
    evidence: "原仓 README 与 ADVANCED.md 列出多种翻译服务；当前维护文档转至 PDFMathTranslate-next"
  - claim: "可集成 Zotero"
    verdict: "partial"
    evidence: "README 链接到独立第三方仓库 guaguastandup/zotero-pdf2zh，不是本项目内置插件"
  - claim: "译出的 PDF 能完整保留复杂论文排版"
    verdict: "partial"
    evidence: "项目介绍称 preserve layout；issues/文档对扫描页、布局模型、ultrafast 启发式模式均有具体限制，因此应理解为尽力保留，不是版式精确保证"
stars: 39239
last_push: "2026-12-25"
status: "active"
verified_by: "steven"
verified_at: "2026-12-25"
related:
  research-loop-skills: "需要读 PDF 并做可追溯证据综合，用 Research Loop；只需要把整篇论文译成保留版式的 PDF，用 PDFMathTranslate"
  researchzy-academic-skills: "要筛选论文并留下系统综述台账，用 Researchzy；要读一篇外文 PDF 的双语排版译本，用 PDFMathTranslate"
---

# PDFMathTranslate / BabelDOC

**处境**：我有一篇公式多、双栏排版复杂的外文论文，想读译文，同时尽量保留原 PDF 的版式

## 交付什么

- **来源**：[`PDFMathTranslate/PDFMathTranslate`](https://github.com/PDFMathTranslate/PDFMathTranslate)（AGPL-3.0，39,239★，2026-12-25 仍有更新，1.x 最新源码版本 1.9.12）；官方 2.x 已迁至 [`PDFMathTranslate/PDFMathTranslate-next`](https://github.com/PDFMathTranslate/PDFMathTranslate-next)（AGPL-3.0，884★，包名 `pdf2zh-next`，基于 BabelDOC）。
- **能做什么**：输入科学 PDF，输出译文版 PDF 或中英双语对照版；支持公式、表格、目录、批注等元素的版式处理。提供 CLI、GUI、Docker；翻译服务可接 Google、DeepL、OpenAI、Ollama 等，具体可用后端依版本与配置。
- **适合什么时候用**：手头有一篇外文论文要精读，尤其是公式、双栏、图表较多，复制粘贴到普通翻译器会破坏阅读上下文时。
- **注意事项**：
  - **“保留版式”不是无损承诺**：复杂数学、表格、扫描页与混合布局必须对照原文检查；译文仅供阅读，不能作为引用或论证依据。
  - **隐私先看翻译后端**：调用云端 API 时，提取出的论文内容会发送给服务商。未发表论文或敏感资料不要默认送云端；配置本地 Ollama 也应先确认实际模型与请求路径。
  - **AGPL-3.0**：个人使用通常直观；将修改版作为网络服务提供或嵌入商业产品时，先评估源码提供义务。
  - **分清 1.x 和 2.x**：原仓仍有 1.9.12 代码维护；官方 2.x 是另一个仓库、包名 `pdf2zh-next`，安装说明不同。
  - **Zotero 是第三方集成**：官方 README 链接的是独立 Zotero 插件，不应误以为是核心自带；公用在线 Demo 也不适合上传敏感稿件。

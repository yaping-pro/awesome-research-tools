---
slug: "cite-verify"
name: "cite-verify"
repo: "jonckr/cite-verify"
category: "audit"
category_label: "自查与核验"
scenario_key: "llm-citation-hallucination-detection"
scenario: "我的论文引用列表由 AI 整理，要投稿前检查是否存在**真实 DOI 配假标题**这类虚假引用（模型最难被察觉的编造）"
license: "MIT"
license_status: "declared"
install: "克隆到 ~/.claude/skills/ 或 ~/.codex/skills/；运行 scripts/install_deps.sh 装 BibTeX 依赖（可选）；支持 Markdown/BibTeX/APA 文本格式"
os: ["macOS", "Linux"]
requires: ["bash、curl、jq、awk、sed、perl（系统自带）", "macOS 还需 textutil（内置）用于 .docx 支持", "Claude Code / Codex"]
limits:
  - "它检查的是**元数据匹配**（DOI/arXiv 号对标题），不能验证论文内容是否真的支持你的观点；必须亲自读原文核实引文用法"
  - "需要网络访问 Crossref API；API 配额可能受限，检查数百篇引文时可能触发限流"
  - "短标题（<3 个有意义词汇）会被标 INSUFFICIENT 要求人工复核，避免假阳性"
  - "仅支持有 DOI、NBER 号、arXiv ID 的引文；无识别号的引用无法自动核验"
claims_checked:
  - claim: "能检测 AI 配对真实 DOI 与假标题的编造"
    verdict: "true"
    evidence: "README 明确说明这是核心特性；示例展示 Ludwig-Mullainathan-Rambachan 真实工作纸号配假标题的检测"
  - claim: "支持 BibTeX、LaTeX、Markdown、APA 等多种格式"
    verdict: "true"
    evidence: "README 与代码注释提及 parse_citation.sh 的格式兼容性；v0.2 新增 BibTeX 直接支持"
  - claim: "零依赖，只用系统自带工具"
    verdict: "true"
    evidence: "README 明确：bash、curl、jq、awk、sed、perl，macOS 还有 textutil；install_deps.sh 仅装可选 BibTeX 解析器"
  - claim: "防篡改与假阳性：subset attack resistance、stopword handling、短标题保护、LaTeX 规范化、Unicode 规范化"
    verdict: "true"
    evidence: "README Security 与 SECURITY.md 详细列出所有对抗防御；tests/ 目录有 20 案例对抗测试套件"
stars: 6
last_push: "2026-04-25"
status: "active"
verified_by: "steven"
verified_at: "2026-12-27"
related:
  research-loop-skills: "要全流程追踪研究证据与引文映射、及停止条件判断，用它；这里只管**投稿前引文核验**，单一职责"
  academic-research-skills: "模拟评审与修改会触发引文新增，改完用这个检查新引文真伪"
---

# cite-verify

**处境**：我的论文引用列表由 AI 整理，要投稿前检查是否存在**真实 DOI 配假标题**这类虚假引用（模型最难被察觉的编造）

## 交付什么

- **来源**：[`jonckr/cite-verify`](https://github.com/jonckr/cite-verify)（MIT，6★，2026-04 建仓、2026-04-25 更新）。零依赖 bash skill，通过 Crossref REST API 核验引文元数据。
- **检测原理**：AI 有时会配对**真实存在的标识符**（DOI、NBER 号、arXiv ID）与**虚构的标题**，这类编造最难肉眼察觉，因为标识符本身有效。cite-verify 通过精确的 F1 匹配（防止截断攻击、stopword 膨胀、短标题误正）对比声称的元数据与 Crossref 规范记录。
- **支持格式**：Markdown、BibTeX、APA 纯文本；v0.2 新增 BibTeX 直接解析。
- **输出**：分级报告（✓ 验证通过、⚠️ 部分匹配需人工复核、✗ 元数据不匹配，附诊断码）+ Markdown 格式易于 diff 对比。
- **适合什么时候用**：论文已定稿、引文由 AI 格式化或新增，要投稿前做最后一道引文真实性检查。
- **注意事项**：
  - **元数据 ≠ 论证支撑**。这工具只能验证"DOI 对不对号"，无法判断论文内容是否真的支持你的观点；必须亲自读原文核实引文用法。
  - **需要网络与 Crossref 配额**：大量查询可能触发 API 限流；建议分批检查。
  - **无标识符的引用无法验证**：教科书、工作报告等无 DOI 的来源需人工检查。
  - **短标题歧义**：少于 3 个有意义词汇的标题会被标 INSUFFICIENT，要求人工复核而非自动通过（防止假阳性）。

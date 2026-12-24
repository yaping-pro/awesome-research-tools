---
slug: "topconf-figure-gallery"
name: "Top-Conf Figure Gallery"
repo: "qwdwqfwq/topconf-paper-figure-gallery"
category: "figures"
category_label: "画图"
scenario_key: "figure-reference-gallery"
scenario: "主图排版没底，想先看看**同类顶会的 Figure 1 都怎么画**，再决定自己动手还是交给工具"
license: "MIT"
license_status: "restricted"
license_note: "代码 MIT；图片版权归原论文作者与出版方，仓库按非商业教育索引并以 CC BY/合理使用收录，另设下架通道，不可当作自有素材复用。"
install: "克隆后双击 index.html 离线浏览画廊；FigureForge 直接开 https://topconf-paper-figure-gallery.cn/forge/"
os: ["any"]
requires: ["浏览器", "FigureForge 需联网，生成功能依赖官方后端"]
limits:
  - "FigureForge 的后端源码不在仓库里（services/ 只有 analytics）：自托管只能拿到静态画廊与图片数据，检索与生成必须用官方在线服务"
  - "图片版权归原论文作者与出版方，不是可免费复用的素材库；照抄进自己的论文有版权风险"
  - "图数口径不一致：画廊写 5,595、FigureForge 写 5,705、帖子写 3,452；以 data/figures.json 实际条目为准"
claims_checked:
  - claim: "收了 2023–2026 年 3452 张顶会主图"
    verdict: "false"
    evidence: "README 徽章与正文均为 5,595 张、年份 2023–2027；FigureForge 段落写 5,705 张。帖子数字已过期或不准确"
  - claim: "整个流程都在浏览器本地跑，模型密钥只存在本机"
    verdict: "false"
    evidence: "README：画廊浏览可离线，但 FigureForge 的语义检索由后端服务提供、模型功能需联网调用 API；仓库无该后端源码"
  - claim: "成品可导出 SVG，拿到 Figma 里继续改"
    verdict: "true"
    evidence: "README 第 5 步：可导出 pptx、vsdx、svg、draw.io"
  - claim: "每张图都附原论文链接"
    verdict: "true"
    evidence: "data/figures.json 记录标题、作者、会议年份与 PDF 来源；卡片链接原文"
  - claim: "Oral / Spotlight / 获奖论文带角标"
    verdict: "true"
    evidence: "README 徽章体系与筛选维度含录取等级；画廊支持按会议、年份、等级、图类型筛选"
stars: 3213
last_push: "2026-12-21"
status: "active"
verified_by: "steven"
verified_at: "2026-12-24"
related:
  paperbanana: "已经知道大概版式、要批量出候选，用 PaperBanana；连版式都没头绪，先来这里翻同类主图"
  scientific-agent-skills: "它家的 scientific-schematics 直接出位图；本条目解决的是「先看参考」这一步"
  cns-skills: "定稿要可编辑矢量主图时用它；画廊的参考图只用来对齐审美"
  scientific-figure-design: "看够了参考、要自己精准控制结构与坐标，用 Draw.io 那套"
---

# Top-Conf Figure Gallery

**处境**：主图排版没底，想先看看**同类顶会的 Figure 1 都怎么画**，再决定自己动手还是交给工具

## 交付什么

- **来源**：[`qwdwqfwq/topconf-paper-figure-gallery`](https://github.com/qwdwqfwq/topconf-paper-figure-gallery)（代码 MIT、图片另行授权，3,213★，2026-09 建仓、2026-12-21 更新）
- **画廊**：ICLR / ICML / NeurIPS / CVPR / ACL / AAAI 的主图（Figure 1 / Teaser），可按会议、年份、录取等级、图类型筛选，也支持标题、作者、关键词检索；OUP/Spotlight/获奖有角标。纯静态站，克隆后双击 `index.html` 即可离线用。
- **FigureForge（在线）**：贴标题+摘要或上传 PDF → 选图类型（framework / pipeline / architecture / conceptual / teaser / taxonomy）→ 勾 2–10 张同类参考图 → 先归纳版式配色再生成 → 导出 **pptx / vsdx / svg / draw.io**，可进 Figma 或 Office 继续改。
- **数据**：`data/figures.json` 记录每张图的标题、作者、会议年份与 PDF 来源；`curation/reviewed.json` 留着换图与移出的理由；有校验 CI（`scripts/validate_gallery.py`）。
- **适合什么时候用**：
  - 第一次写某会议的论文，不知道主图该长什么样。
  - 组会 PPT 感太重，想对照顶会排版找差距。
- **注意事项**：
  - **FigureForge 不是本地跑**。帖子说“全程浏览器本地、密钥只在本机”，与 README 不符：离线只有静态画廊，检索和生成走官方后端，仓库里没有那段源码，自托管拿不到。
  - **图片不能直接用**。版权归作者与出版方，按 CC BY/学术合理使用索引，仓库自己设了下架请求模板。引用参考可以，搬进自己的论文不行。
  - **数字口径**：画廊 5,595、FigureForge 5,705、帖子 3,452，三者不一致，别拿帖子数字去引用。

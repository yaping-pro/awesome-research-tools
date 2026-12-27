# Awesome Research Tools

> 科研 Agent 工具**按处境检索**的清单：每一条都写明交付什么、有哪些硬限制、宣传里哪句站不住。不看星标排名，只看你此刻该用哪个。

![entries](https://img.shields.io/badge/entries-50-2ea043) ![active](https://img.shields.io/badge/active-50-2ea043) ![verified](https://img.shields.io/badge/verified-2026-12-27-1f6feb) ![license](https://img.shields.io/badge/docs-CC--BY--4.0-lightgrey) [![ci](https://github.com/yaping-pro/awesome-research-tools/actions/workflows/ci.yml/badge.svg)](https://github.com/yaping-pro/awesome-research-tools/actions/workflows/ci.yml)

**中文** · [English](README.en.md)

## 为什么不是又一个 awesome 列表
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/architecture-dark.svg">
  <img src="docs/assets/architecture-light.svg" alt="Awesome Research Tools 架构：3 入口 → 全部条目 → 自动生成 README/catalog，CI 门禁" width="100%">
</picture>

| | 星标排行榜 | 链接清单 | 本仓库 |
|---|---|---|---|
| 收录方式 | 自动爬取 | 谁都能加 | 人工核验，逐条署 `verified_by` |
| 排序依据 | stars / 增量 | 字母序 | **你此刻的处境**（`scenario_key` 全局唯一） |
| 写不写缺点 | 不写 | 偶尔 | **必填** `limits`，至少一条硬限制 |
| 宣传与事实 | 照抄 | 照抄 | `claims_checked`：宣称 → 裁定 → 证据 |
| 失效处理 | 掉出阈值即消失 | 链接烂掉 | 标 `stale` 保留，附失效原因 |
| 给谁用 | 人 | 人 | **人 + Agent**（`catalog.json` + `find.py` 检索） |

## 它长什么样：一条真实查询

```console
$ python3 scripts/find.py "审稿意见不知道从哪写"
 40  paper2rebuttal  (投稿与返修)
     处境：我收到审稿意见了，对着几页提问不知道从哪写起
     限制：只搭框架，不替你补实验
     安装：conda Python 3.10，配 .env 模型 key 后跑 app.py
```

命中靠处境词，不靠工具名——你不需要先知道它叫什么。能不能进来，由下面六条决定。

## 收录门禁（六条，任一不过不进正文）

1. **许可可判定**：无 LICENSE 或非商业许可 → 标 🔒 并在档案里写明后果，不静默收录。
2. **有可执行入口**：SKILL.md / CLI / MCP / 脚本；纯提示词堆砌或论文附件不算。
3. **场景互斥**：`scenario_key` 全局唯一；能与已有条目互换的，合并或拒绝。
4. **至少一条宣传经核对**：写进 `claims_checked`，允许裁定为 `false`，但必须写。
5. **近 12 个月有提交**：否则只能以 `stale` 入库。
6. **不碰红线**：盗版语料、默认白送未发表全文或审稿材料给陌生服务、无来源的“通过检测”承诺。核心功能必须外传时（例如单张图路径识别），`limits` 第一条须写明外传什么、发往哪里、代价多少。

完整方法与复核流程见 [docs/methodology.md](docs/methodology.md)，提 PR 前读 [CONTRIBUTING.md](CONTRIBUTING.md)。

## 我现在什么情况？

### 选题与假说 · 还没动手，先想清楚问什么

| 你的处境 | 档案 | 一道硬限制 |
|---|---|---|
| 我有好几种解释都说得通，拿不准下一步该比较什么 | [Taste Amplifier](entries/taste-amplifier.md) | 只做定性推演，不自动建结构方程 |

### 文献与调研 · 读什么、别人做到哪了

| 你的处境 | 档案 | 一道硬限制 |
|---|---|---|
| 我要对一批对象做横向对比（十几款工具/竞品/论文），先自己定好几个对比字段，再逐项深挖，最后汇总成一张带目录的报告，中… | [Deep Research Skills](entries/deep-research-skills.md) | 深度调研阶段的质量取决于宿主 WebSearch：OpenCode 不设 OPENCODE_ENABLE_EXA=1 只剩… |
| 我要写综述/摸底报告，越快越好 | [Hyperresearch](entries/hyperresearch.md) | DRACO 榜首与 250+ 来源属作者自报，样本仅 10 题 |
| 我要开题一个陌生领域，连搜什么关键词都不知道，需要从零开始系统地追踪该领域的所有权威来源、主要学者、核心论文、一次文献… | [`imozuru`](entries/imozuru.md) | 依赖 AI 判断「什么是权威来源」，仍可能漏掉隐没的分支文献或非英语权威 |
| 我只有一篇喜欢的论文，想顺着它读下去 | [Citation Snowball](entries/citation-snowball.md) | 无 S2 key 时走公共池，单次 5–20 分钟 |
| 我要能交出去的文献总表，每条引用都得查得到 | [Literature Review Toolkit](entries/literature-review-toolkit.md) | 1,158 篇仅检索跑道约 1.5 小时 |
| 我要做系统综述或 Meta 分析，检索过程、每条排除理由、PRISMA 流程都得留下能被人复查的台账 | [Researchzy Academic Skills](entries/researchzy-academic-skills.md) | 只有 researchzy 这一个插件需要 Researchzy 账号（商业服务 researchzy.com）；其余 7… |

### 动笔写作 · 从空白页到能投的英文稿

| 你的处境 | 档案 | 一道硬限制 |
|---|---|---|
| 我的结论明明有证据，却写得像在提前认错 | [Anti-Defensive Writing](entries/anti-defensive-writing.md) | 纯规范无脚本无评测，弱模型易删过头 |
| 思路和实验数据都有了，就差把它写成顶会英文 | [Best Paper Writing Skill](entries/best-paper-writing-skill.md) | 只覆盖 Title/Abstract/Intro/Method/Experiments 与配图规划，不做 related… |
| 我不知道顶会论文的「规矩」，或者导师说我故事没讲清 | [ZLab 顶会写作规范](entries/zlab-writing-guide.md) | 是规范与检查清单，不是自动改写器 |

### 画图 · 图不好看、不合规、改不动

| 你的处境 | 档案 | 一道硬限制 |
|---|---|---|
| 我要一张能投稿、还能改字的机制图/主图 | [CNS Skills](entries/cns-skills.md) 🔒 许可受限 | 非商业许可，商用不行 |
| 我有现成的 Draw.io 图、草图或架构源文件，想用对话让 AI 修改/重画，同时保留每个图形对象可编辑、可撤销 | [Next AI Draw.io](entries/next-ai-draw-io.md) | 通过模型生成/修改时，当前画布、上传的图像/PDF或源文件内容会作为上下文交给所配置的模型服务；API key 保存在浏览… |
| 我要论文里的方法框图，而且事后还得能用 Draw.io 改 | [Scientific Figure Design](entries/scientific-figure-design.md) | 只管框图/流程图，统计数据图不归它 |
| 我只有方法段落和一句图注，没有任何参考图，想先一次看多版框架图再挑一个 | [PaperBanana](entries/paperbanana.md) | 产物是位图 PNG：改字、改线、投稿要求矢量时仍要重画，不能像 PPTX/SVG 那样直接编辑 |
| 主图排版没底，想先看看同类顶会的 Figure 1 都怎么画，再决定自己动手还是交给工具 | [Top-Conf Figure Gallery](entries/topconf-figure-gallery.md) 🔒 许可受限 | FigureForge 的后端源码不在仓库里（services/ 只有 analytics）：自托管只能拿到静态画廊与图片… |
| 我想先知道「什么算学术图表合格」 | [ZLab 科研制图规范](entries/zlab-figure-guide.md) | 只定标准不出图 |
| AI 画的图全是“左边输入—中间模型—右边输出”，我想按论文类型换一种图结构再让模型画 | [CCF-Figure](entries/ccf-figure.md) | 它不画图：只输出英文绘图提示词，实际出图要靠你接的图像模型，且成图后科学准确性仍要人核 |
| 我要汇报/网页/博客里的漂亮矢量图 | [Diagram Design](entries/diagram-design.md) | 面向演示/文档版式，不是期刊栏宽规范 |
| 我要的统计图得像 Nature/Cell/Science 的图：字号、栏宽、矢量导出、色盲友好都对，还想出图前被审稿人… | [Academic Figure Skill](entries/academic-figure-skill.md) | 它是 Skill 包 + 生产脚本，需要本机有 Python 或 R 运行环境；脚本依赖缺失时先补齐，首次跑要自己处理环境 |
| 我用 matplotlib 画图，要快速应用 IEEE/Nature/Science 等顶刊的风格规范（字号、栏宽、色… | [SciencePlots](entries/scienceplots.md) | 依赖 LaTeX 完整安装；未装 LaTeX 或配置不当会导致矢量渲染失败，退化为 raster 低分辨率 |
| 我只有一张 PNG 版示意图，想改成能拖能改字的 PPT/AI，不想从头重画 | [cell_su7](entries/cell-su7.md) | 图像要上传到第三方服务 xiaomiao-ai.com 做路径识别：未发表图/涉密图先自行评估，别直接丢 |
| 研究报告已经写完，要配数据图表、剖面图、地图，还得让它们看起来像同一个设计师做的 | [Research Visuals（Google）](entries/research-visuals.md) | 97.5% 那组数据是 AI 评审（Gemini 4 系模型）盲测、40 主题 80 组对比，不是人类偏好投票；帖子写成「… |
| 我要统计图/实验表，还想以后改数字 | [PaperDraw](entries/paperdraw.md) | 生成的是图片与重建命令，需要 LaTeX 才能装配 |

### 自查与核验 · 怕被拒、怕数字对不上

| 你的处境 | 档案 | 一道硬限制 |
|---|---|---|
| 我想知道这稿能不能中，跟往年录用差在哪 | [P-Accept](entries/p-accept.md) | AUC≈0.72 的相对定位，不替代真实评审 |
| 我的稿子读起来一眼 AI 味，模板句和机械过渡满天飞 | [AIGC Reduce](entries/aigc-reduce.md) | 不承诺任何检测分数：确定性替换仅挪约 0.01 |
| 我的论文引用列表由 AI 整理，要投稿前检查是否存在真实 DOI 配假标题这类虚假引用（模型最难被察觉的编造） | [`cite-verify`](entries/cite-verify.md) | 它检查的是元数据匹配（DOI/arXiv 号对标题），不能验证论文内容是否真的支持你的观点；必须亲自读原文核实引文用法 |
| LaTeX 定稿了，想全面体检一遍 | [ZLab 论文自查](entries/zlab-ai-paper-checking.md) | 纯写作规范体检，不核对代码实现 |
| 我有论文也有代码，怕数字对不上 | [PaperDoctor](entries/paperdoctor.md) | 依赖 PDF 解析质量，公式与表格易漏 |
| 我的论文投稿前要检测数据表是否有复制、拼凑、随机数伪装的痕迹，以及图片是否在论文内或跨论文被重复使用，特别是医学、生命… | [NoFake](entries/nofake.md) | 主要面向医学、生命科学论文，其他学科（物理、化学、工程）的检测规则可能不完全适配 |

### 投稿与返修 · 会议规则、返修、工程闭环

| 你的处境 | 档案 | 一道硬限制 |
|---|---|---|
| 我要让 AI 直接改 LaTeX 源码、重编译、再验 PDF | [TexAgent Skills（PKU）](entries/texagent-aaai.md) | 新仓（2026-12-05 建仓），成熟度靠论文背书，不是社区长期打磨的产物 |
| 我收到审稿意见了，对着几页提问不知道从哪写起 | [Paper2Rebuttal](entries/paper2rebuttal.md) | 只搭框架，不替你补实验 |
| 我手上有一堆审稿意见（或 AI 预审结果），要判断哪些真必须改、哪些是审稿人读错了，然后把有效的直接改进 LaTeX | [PaperJury](entries/paperjury.md) | 只做 CS 会议 LaTeX 稿的评审与直改；官方明说 not for 从零写论文、生成图、写正式 rebuttal |
| 我稿子写完了，想先被一轮严格的模拟评审挑毛病、按意见改完再投 | [Academic Research Skills（ARS）](entries/academic-research-skills.md) 🔒 许可受限 | CC BY-NC 4.0：非商业许可，商业代写或机构对外服务不可用 |
| 我要查双盲匿名/CFP/BibTeX 真伪，顺手写个 Rebuttal | [Research Paper Lifecycle Skills](entries/research-paper-lifecycle-skills.md) | 42 个 skill 粒度高，需按阶段挑用 |

### 汇报与海报 · 组会、答辩、ePoster

| 你的处境 | 档案 | 一道硬限制 |
|---|---|---|
| 我要做学术会议海报，之后还得自己改数字 | [Research Poster Skill](entries/research-poster-skill.md) | 0★ 新仓，先跑自带示例验证渲染链 |
| 我要网页版演示（Markdown 写、带演讲备注） | [Snap Skills（create-presentation）](entries/snap-skills.md) 🔒 无 LICENSE | 产出 Slidev 网页演示，不生成 .pptx/Keynote |
| 组会/答辩要讲一篇论文，要好看 | [Paper Craft Skills](entries/paper-craft-skills.md) 🔒 无 LICENSE | 幻灯片整页是图片，导出后改不了文字与数值 |

### 领域专用 · 通用工具解决不了的问题

| 你的处境 | 档案 | 一道硬限制 |
|---|---|---|
| 我只想快速查文献/变异/通路/药物/临床试验 | [BioMCP](entries/biomcp.md) | Europe PMC 常超固定 12s 超时（issue #297） |
| 我要做生信/药理/药物发现的多步流程 | [ToolUniverse](entries/tooluniverse.md) | 2700+ 工具全量注入会爆上下文，用 Compact Mode |
| 我要做空间转录组/单细胞/化学信息学这类具体分析，不想自己拼库 | [AlterLab Academic Skills](entries/alterlab-academic-skills.md) | 241 个 skill 全装会挤占上下文，按领域装 |
| 我做经济学/政策实证（DID/IV/RDD） | [EconAgentSkills](entries/econagentskills.md) | 2026-05 后停更 |
| 我有一堆荧光/显微图像要计数、定量、分割 | [Fiji Skill](entries/fiji-skill.md) | get_image_content 只截当前图，不截整窗 |
| 我在 3D Slicer 里要把 CT/MRI 里的器官或病灶分割出来：鼠标点几下、画一笔、拉个框就出 3D 分割，不… | [SlicerNNInteractive](entries/slicer-nninteractive.md) | 模型权重是 CC BY-NC-SA 4.0（非商用），代码才 Apache-2.0；商用要单独确认授权 |
| 我有一篇公式多、双栏排版复杂的外文论文，想读译文，同时尽量保留原 PDF 的版式 | [PDFMathTranslate / BabelDOC](entries/pdfmathtranslate.md) | PDF 排版保留是尽量而非逐像素保证；复杂表格、公式、扫描页、双栏混排仍需人工对照原文，译文不能代替原论文 |
| 我写 3D Slicer / 医学影像处理代码 | [Slicer Skill](entries/slicer-skill.md) | 必须先跑 setup.sh 建索引，full 约 15 GB |
| 我要让 AI 直接操作 OriginPro 出图（Windows） | [Origin Pro MCP](entries/origin-pro-mcp-skill.md) | Windows 独占，需正版 OriginPro |
| 我想让 AI 直接生图 + 自动挑毛病，先看几个版本 | [Scientific Agent Skills（K-Dense）](entries/scientific-agent-skills.md) | 177 个 skill 全装显著挤占上下文 |

### 全自动科研 · 看趋势，不日常用

| 你的处境 | 档案 | 一道硬限制 |
|---|---|---|
| 我想亲眼看看 AI 能不能自己跑完一轮科研 | [AI-Scientist（Sakana）](entries/ai-scientist.md) | 会执行 LLM 写的代码，必须容器化断网 |
| 我有一个会影响决策的研究问题，想让 Agent 有边界地找证据、做必要检查，并留下可复查的过程记录 | [Research Loop Skills](entries/research-loop-skills.md) | 附带的校验器只检查记录结构、引用路径、预算字段和结案条件；不判断科学真伪、来源可信度，也不强制实时花费上限 |
| 我已经有研究想法和实验记录，想让多 Agent 把它们整理成一份带文献综述、图表和 LaTeX 结构的论文初稿 | [PaperOrchestra](entries/paper-orchestra.md) | 这是多 Agent 成稿框架，不是研究验证器；输出中的引用、数字、实验结论、新颖性与图表都必须由作者对原始数据逐项核对，禁… |

## 用命令行查，而不是靠记忆

```bash
python3 scripts/find.py "审稿意见不知道从哪写"          # 按处境检索
python3 scripts/find.py show rebuttal-drafting          # 看完整档案
python3 scripts/find.py install rebuttal-drafting       # 只要安装步骤
python3 scripts/find.py list --category figures --json  # 机器可读
```

`catalog.json` 是同一份数据的机器视图；Agent 直接读它，或用 `find.py --json` 查询。

## 许可需要你自己确认

| 条目 | 许可 | 后果 |
|---|---|---|
| [`academic-research-skills`](entries/academic-research-skills.md) | CC-BY-NC-4.0 | CC BY-NC 4.0：仅限非商业使用，机构对外的代写/润色服务、商业产品集成都不行；改造后分发需署名。 |
| [`cns-skills`](entries/cns-skills.md) | PolyForm-Noncommercial-1.0.0 | PolyForm Noncommercial 1.0.0：学术/个人可用，商用不行；字体资产 AGPL-3.0 带嵌入例外。 |
| [`paper-craft-skills`](entries/paper-craft-skills.md) | 无 LICENSE（默认保留所有权利） | 仓库无 LICENSE 文件且 2026-05 后停更；本地自用可以，fork/再分发需联系作者。 |
| [`snap-skills`](entries/snap-skills.md) | 无 LICENSE（默认保留所有权利） | 仓库无 LICENSE 文件，默认保留所有权利；本地自用可以，不能再分发。 |
| [`topconf-figure-gallery`](entries/topconf-figure-gallery.md) | MIT | 代码 MIT；图片版权归原论文作者与出版方，仓库按非商业教育索引并以 CC BY/合理使用收录，另设下架通道，不可当作自有素材复用。 |

🔒 的条目**能用但不能再分发**（或商用）；本仓库只记录事实，不代你承担许可风险。

## 明确不收的

被否掉的项目与被合并的候选记在 [appendix/rejected.md](appendix/rejected.md)，附拒绝理由——收录标准要能被质询。

## 保鲜机制

- `scripts/refresh.py` 每周核对 stars / 最后推送 / 归档状态，超过 12 个月无提交自动标 `stale`。
- 每条档案都有 `verified_by` 与 `verified_at`；超过 6 个月未复核会在档案顶部提示。
- 反馈用不了比推荐新条目更有价值：请用 `stale.yml` issue 模板，写清你的场景和实际结果；已确认的记录进 [docs/field-notes.md](docs/field-notes.md)。
- 反馈 SLA：48 小时内分类；能复现的 7 天内改档案，不能复现的把反证写进条目，两边可见。

## 许可

- 文档与档案文本：**CC BY 4.0**（署名即可转载，含改编）。
- 脚本：**MIT**。
- 本仓库不收录、不托管任何第三方代码；条目中的 `install` 只是指向上游的说明。

---

<sub>README 由 `scripts/build.py` 从 `entries/*.md` 生成，请勿手改。</sub>

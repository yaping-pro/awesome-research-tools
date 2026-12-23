---
slug: "taste-amplifier"
name: "Taste Amplifier"
repo: "ddunun/taste-amplifier"
category: "hypothesis"
category_label: "选题与假说"
scenario_key: "hypothesis-triangulation"
scenario: "我有**好几种解释都说得通**，拿不准下一步该比较什么"
license: "Apache-2.0"
license_status: "declared"
install: "复制 skills/taste-amplifier（含 references）到 ~/.agents/skills"
os: ["any"]
requires: ["Agent Skills 运行时"]
limits:
  - "只做定性推演，不自动建结构方程"
  - "2026-12-17 建仓、rc 试用版"
claims_checked: []
stars: 5
last_push: "2026-12-17"
status: "active"
verified_by: "steven"
verified_at: "2026-12-23"
related:
  citation-snowball: "读什么"
  hyperresearch: "搜什么"
---

# taste-amplifier

**处境**：我有**好几种解释都说得通**，拿不准下一步该比较什么

## 交付什么

- **来源**：[`ddunun/taste-amplifier`](https://github.com/ddunun/taste-amplifier)（Apache-2.0，中文，`1.6.0-rc.5` 试用版）
- **简介**：**中文科研 Skill，管的是「选题与假说」这一步**，主要面向生物医学。它的立场很明确：**助手不替你定方向，只帮你把现有的证据和没解释的现象摆清楚**。五步闭环——① 定问题（第一性原理，把「亲眼看到的」与「猜到的」分开）② 查文献与公开数据、画稀疏世界模型并保留未知 ③ 用 **Pearl 因果之梯**推演（看到什么 / 主动改变会怎样 / 当时换做法又会怎样），卡住时提出 **Jump**（结构映射，借别的领域看同一关系）④ 挑出能**分开两种解释**的关键比较 ⑤ 更新模型并留一页交接。三个支点写在 SKILL.md 顶上：`Creativity First` / `Evidence Aware` / `Experiment Validated`；配套 5 份 reference（认知规则、证据与工具、组会简报模板、笔记与隐私、taste loop）。
- **适合什么时候用**：
  - 组会前对着「这个基因高了一倍」这类结果，想先确认自己问的是不是真问题。
  - 候选机制列了十条却难以取舍——它会在这种时候主动喊停、建议换个问法（这正是帖子说的「肯喊停的搭子」）。
- **注意事项**：
  - **2026-12-17 才建仓、5 star、`rc` 试用版**：当方法论试验田用，别当成熟产品。
  - **只做定性推演**，不自动建严格结构方程模型；模型与联网都来自你现用的 AI 工具，最终验证仍靠实验。
  - 安装就是把 `skills/taste-amplifier` 整个文件夹（含 `references`）复制到 `~/.agents/skills`；仓库还带离线 HTML 演示（`docs/v1.6/WALKTHROUGH.html`），可以先不装、用浏览器自己调细胞比例看均值怎么变。
  - 与 `citation-snowball`/`hyperresearch` 的分工：那两者解决「读什么、搜什么」；这个解决「**该问什么、哪些解释还没被排除**」。

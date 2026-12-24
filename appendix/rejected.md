# 评估过但不收录

记录否掉的项目与理由，避免下一个人重复调研，也让收录标准可被质询。

| 项目 | 星 | 拒绝理由 |
|---|---|---|
| [`Einsia/InsightPro`](https://github.com/Einsia/InsightPro) | 192 | 无 LICENSE 文件；形态是论文实验工件（benchmark / prompt / 数据快照），不是可安装 skill。方向（AI 论文知识库 + idea 查新）至今仍空缺，等上游补许可并收敛为 skill 再评估。 |
| 仅托管服务、无源码的科研问答站 | — | 无可执行入口、语料来源不可核（含盗版全文），且无法审计。 |

## 关于“无 LICENSE 但仍收录”的条目

`snap-skills`、`paper-craft-skills`、`Paper2Rebuttal` 三个仓库没有 LICENSE 文件，仍留在 `entries/` 里，原因是：它们能力不可替代，且本地自用不构成再分发。代价已在每个档案的 `license_note` 与 README 的 🔒 区写明——**你不能 fork 后再发布，也不能用于商业产品**。

## 被合并的候选

与既有条目可互换的推荐不会单独立条目，而是并入更具体的那条（例如“又一个论文润色 skill”并入 `aigc-reduce` 或 `anti-defensive-writing`，按它治的是机器味还是立场弱来分流）。

## `definitelyanalien/scientific-paper-writer-skill-claude`（2026-12-23 评估）

帖子称它「提供 Python 检查脚本，而不只是依靠大模型的主观判断」，但**仓库里没有任何 `.py` 文件或 `scripts/` 目录**：`SKILL.md` 的 `compatibility` 字段写着 "Bundled Python scripts (scripts/)… `scripts/build_latex.py`"，而该目录不存在。技能的主体是 8 份 reference 加两个 LaTeX 模板，属纯规范路线。

拒绝理由（三条独立成立）：

1. 门禁 2（可执行入口）与门禁 4（宣传核对）同时不过：宣称的脚本缺失，且无法验证其检查能力。
2. 2026-09-04 单次提交后再无更新，1★；`status` 会是 `stale` 级别的新仓。
3. 场景不互斥：IMRaD 结构、引文完整性、投稿前审查，已被 `scientific-writing`（K-Dense，含 8 个离线 CLI 与 CONSORT/STROBE/PRISMA 匹配）、`zlab-writing-guide`、`zlab-ai-paper-checking` 覆盖；原作者若补上 `scripts/` 并给出一次真实运行结果，可按「LaTeX 模板 + 期刊 checklist」重新评估，但需先说清与前者的二选一边界。

## `mengxizhuo/fuckAIGC`（2026-12-24 评估）

帖子把它描述为“研究了 AI 写作模板味的开源项目，参考 1985—2005 教材语体”，并配了一条把仓库封装成 SKILL 的提示词。仓库实际内容：`LICENSE` + `README.md` + `prompt.md` 三个文件，2026-12-21 建仓并当日推送，V1.0。

拒绝理由（四条独立成立）：

1. **门禁 2 不过**：纯提示词，无 `SKILL.md`、无脚本、无 CLI。帖子里那条“封装成 SKILL”的指令本身就是需求，不是已交付的能力。
2. **门禁 3 不过**：与 `aigc-reduce` 同一处境（“我的稿子有 AI 味”），能互换；且两者对“检测分数”的态度相反，并存会让读者分不清该信谁。
3. **门禁 6 触线**：README 与 prompt 把“把知网 AIGC 率压到 0%”当唯一目标，给出 `0.0%` / `2.0%` 的实测表，但样本量、检测器版本、原文均未公开，属作者自报的分数承诺。这正是 `aigc-reduce` 明确拒绝的做法（它自己写“不承诺任何分数”）。
4. **维护痕迹为零**：单日单次提交，240★，无 issue 处理、无版本演进。

若你要的是“老派教材语体”这个具体技法，可作为风格选项写进 `aigc-reduce` 的用法说明，而不是单独收一个以规避检测为唯一目标的项目。**收录它等于替一个“通过检测”的承诺背书，这与本仓库的核验立场冲突。**

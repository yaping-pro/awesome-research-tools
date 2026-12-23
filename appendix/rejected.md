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

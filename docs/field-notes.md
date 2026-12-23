# 实地记录（field notes）

只收**亲手跑过或逐字核对过**的结论。每条写清：环境、动作、结果、与档案哪一行有关。

没有这类记录时宁可留空，不用「据说」填充。

## 模板

```
### <slug> — <一句话结论>
- 环境：OS / 版本 / 依赖
- 动作：跑的哪条命令或哪个流程
- 结果：报错原文或关键输出
- 影响：应修改 limits / claims_checked / install 的哪一行
- 日期 / 记录人
```

## 已记录

### biomcp — PyPI 包名不是 `biomcp`
- 环境：macOS arm64，Python 3.12
- 动作：`pip install biomcp`
- 结果：No matching distribution found；官方包名是 **`biomcp-cli`**
- 影响：档案 `install` 已写明，新手按仓库名装会失败
- 2026-12-23 / steven

### origin-pro-mcp-skill — 工具数可复算
- 环境：本地浅克隆 + `grep -rc '@mcp.tool'`
- 结果：project 4 + worksheet 5 + graph 5 + style 5 + fitting 2 + labtalk 2 = **23**，与宣称一致
- 影响：`claims_checked` 记 `true`；Windows/OriginPro 依赖仍是主限制
- 2026-12-23 / steven

### Texagent-aaai — 数字来自论文摘要，不是 README
- 动作：读 arXiv:2612.28517 摘要原句
- 结果：`from 0.614 under the No skill condition to 0.856`，750 任务 / 六族 21 子类型
- 影响：`claims_checked` 记 `true`，并注明“仓库成熟度靠论文背书”
- 2026-12-23 / steven

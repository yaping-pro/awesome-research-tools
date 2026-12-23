# 贡献指南

两种贡献，价值不同：

- **“这个用不了 / 结论不对”** —— 比推荐新条目更有价值，优先处理。
- **新条目** —— 必须比仓库里已有的更具体，否则会被合并或拒绝。

## 提之前自检

```bash
python3 -m pip install -r requirements.txt
python3 scripts/validate.py
python3 scripts/build_index.py
```

三条都过，再提 PR。

## 新增条目：复制模板

在 `entries/` 新建 `<slug>.md`（slug 全小写连字符，且与仓库名可不同）。front matter 至少包含：

```yaml
---
slug: "your-slug"
name: "Display Name"
repo: "owner/name"
category: "figures"          # hypothesis|literature|writing|figures|audit|submission|presentation|domain|autonomy
category_label: "画图"        # 必须与 category 对应，见 scripts/validate.py
scenario_key: "unique-kebab-key"
scenario: "我此刻的具体处境（第一人称，一句话）"
license: "MIT"
license_status: "declared"    # declared|missing|restricted
install: "怎么装（一行可执行）"
os: ["any"]                   # any|Linux|macOS|Windows（any 必须单独出现）
requires: ["Python 3.10+"]
limits:
  - "一条会让人踩坑的硬限制"
claims_checked:
  - claim: "宣传原话"
    verdict: "true"           # true|partial|false|unverified（必须加引号）
    evidence: "SKILL.md §X / issue #12 / arXiv 原句"
stars: 123
last_push: "2026-12-01"
status: "active"
verified_by: "your-github-handle"
verified_at: "2026-12-23"
related:
  other-slug: "什么情况下选它而不选这个"
---

# Display Name

**处境**：……

## 交付什么

……

## 坑在哪

……
```

字段含义与判定规则见 [docs/methodology.md](../docs/methodology.md)。

## PR 检查清单

- [ ] `scenario_key` 没被占用（`grep -r scenario_key: entries/`）
- [ ] 能说清“与最接近的条目在什么情况下二选一”，并写进 `related`
- [ ] 至少一条 `limits` 是真会在使用中咬人的限制
- [ ] `claims_checked` 至少一条，或写明无需核对的原因
- [ ] 无 LICENSE 的条目已设 `license_status: missing` + `license_note`
- [ ] `python3 scripts/validate.py && python3 scripts/build_index.py` 通过
- [ ] 没有手改 `README.md` 或 `catalog.json`（它们由脚本生成）

## 不接受

- 只有链接、没有“什么时候用/别用”的推荐
- “效果很好”“强烈推荐”类表述
- 无许可证却要求当作可分发项目收录（只能进 🔒 区，且必须写后果）
- 盗版语料、规避学术诚信披露的工具、要求上传未发表稿件的服务

## 反馈失效

用 `stale.yml` issue 模板，写清：你用它做了什么、实际结果、与档案哪一行不符。这类 issue 会被优先转成 `limits` / `claims_checked` 的修订。

## 反馈 SLA

- **48 小时内**：每条 `stale-report` 至少被分类一次（需要更多信息 / 已复现 / 无法复现）。
- **已复现**：7 天内改 `limits` 或 `claims_checked`，并在 [docs/field-notes.md](docs/field-notes.md) 留一条记录。
- **无法复现**：不改结论，但在条目里补一句“存在相反证据 + 你的环境”，保持两边可见。
- 复核时**不改** `verified_at` 的作者归属；署名给报告者。

这条 SLA 本身也接受质询：如果它长期做不到，应当删掉而不是挂着。

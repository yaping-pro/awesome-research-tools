## 这条 PR 做了什么

<!-- 新增条目 / 修订既有条目 / 工具或 CI -->

## 新增条目检查

- [ ] `scenario_key` 未被占用：`grep -rn scenario_key: entries/`
- [ ] 写清了与最接近条目的二选一边界（`related`）
- [ ] 至少一条 `limits` 是真会咬人的限制
- [ ] `claims_checked` 至少一条并附证据位置
- [ ] 无 LICENSE 的条目已设 `license_status` + `license_note`
- [ ] `python3 scripts/validate.py && python3 scripts/build_index.py` 通过
- [ ] 没有手改 `README.md` / `catalog.json`

## 证据

<!-- 关键论断的出处：文件路径:行号、issue 号、arXiv 原句 -->

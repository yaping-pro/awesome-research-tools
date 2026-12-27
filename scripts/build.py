#!/usr/bin/env python3
"""Generate README.md and catalog.json from entries/.

README is generated, never hand-edited: the source of truth is one file per
project under entries/. CI runs this with --check and fails when README drifts.

    python3 scripts/build.py           # write README.md + catalog.json
    python3 scripts/build.py --check   # exit 1 if README/catalog are stale
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import pathlib
import re
import sys

import yaml

ROOT = pathlib.Path(__file__).resolve().parents[1]
ENTRIES = ROOT / "entries"
README = ROOT / "README.md"
CATALOG = ROOT / "catalog.json"

CATEGORY_ORDER = [
    ("hypothesis", "选题与假说", "还没动手，先想清楚问什么"),
    ("literature", "文献与调研", "读什么、别人做到哪了"),
    ("writing", "动笔写作", "从空白页到能投的英文稿"),
    ("figures", "画图", "图不好看、不合规、改不动"),
    ("audit", "自查与核验", "怕被拒、怕数字对不上"),
    ("submission", "投稿与返修", "会议规则、返修、工程闭环"),
    ("presentation", "汇报与海报", "组会、答辩、ePoster"),
    ("domain", "领域专用", "通用工具解决不了的问题"),
    ("autonomy", "全自动科研", "看趋势，不日常用"),
]
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import find as finder  # noqa: E402  (same directory; gives the README a real example)

LICENSE_MARK = {"declared": "", "missing": " 🔒 无 LICENSE", "restricted": " 🔒 许可受限"}


def load() -> list[dict]:
    entries = []
    for path in sorted(ENTRIES.glob("*.md")):
        if path.name.startswith("_"):
            continue
        text = path.read_text(encoding="utf-8")
        end = text.find("\n---\n", 4)
        meta = yaml.safe_load(text[4:end])
        meta["_path"] = f"entries/{path.name}"
        entries.append(meta)
    return entries


def one_line(text: str, limit: int = 78) -> str:
    text = re.sub(r"[*`]", "", " ".join(str(text).split()))
    return text if len(text) <= limit else text[: limit - 1].rstrip() + "…"


def norm(value):
    """YAML may hand back date objects; JSON needs plain strings."""
    if isinstance(value, (dt.date, dt.datetime)):
        return value.isoformat()
    if isinstance(value, list):
        return [norm(v) for v in value]
    if isinstance(value, dict):
        return {k: norm(v) for k, v in value.items()}
    return value


def as_catalog(entries: list[dict]) -> dict:
    fields = [
        "slug", "name", "repo", "category", "category_label", "scenario_key",
        "scenario", "license", "license_status", "license_note", "install",
        "os", "requires", "limits", "claims_checked", "stars", "last_push",
        "status", "verified_by", "verified_at", "related",
    ]
    return {
        "count": len(entries),
        "schema": "entries/_schema.json",
        "entries": [
            {k: norm(e[k]) for k in fields if k in e} | {"dossier": e["_path"]}
            for e in sorted(entries, key=lambda e: e["slug"])
        ],
    }


def render_readme(entries: list[dict]) -> str:
    latest_verified = max(e["verified_at"] for e in entries)
    active = sum(1 for e in entries if e["status"] == "active")
    flagged = [e for e in entries if e["license_status"] != "declared"]
    stale = [e for e in entries if e["status"] != "active"]
    lines: list[str] = []
    a = lines.append

    a("# Awesome Research Tools")
    a("")
    a("> 科研 Agent 工具**按处境检索**的清单：每一条都写明交付什么、有哪些硬限制、宣传里哪句站不住。不看星标排名，只看你此刻该用哪个。")
    a("")
    a(
        f"![entries](https://img.shields.io/badge/entries-{len(entries)}-2ea043)"
        f" ![active](https://img.shields.io/badge/active-{active}-2ea043)"
        f" ![verified](https://img.shields.io/badge/verified-{latest_verified}-1f6feb)"
        f" ![license](https://img.shields.io/badge/docs-CC--BY--4.0-lightgrey)"
        " [![ci](https://github.com/yaping-pro/awesome-research-tools/actions/workflows/ci.yml/badge.svg)]"
        "(https://github.com/yaping-pro/awesome-research-tools/actions/workflows/ci.yml)"
    )
    a("")
    a("**中文** · [English](README.en.md)")
    a("")
    a("## 为什么不是又一个 awesome 列表")
    a('<picture>')
    a('  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/architecture-dark.svg">')
    a('  <img src="docs/assets/architecture-light.svg" alt="Awesome Research Tools 架构：3 入口 → 48 条档案 → 自动生成 README/catalog，CI 门禁" width="100%">')
    a('</picture>')
    a("")
    a("| | 星标排行榜 | 链接清单 | 本仓库 |")
    a("|---|---|---|---|")
    a("| 收录方式 | 自动爬取 | 谁都能加 | 人工核验，逐条署 `verified_by` |")
    a("| 排序依据 | stars / 增量 | 字母序 | **你此刻的处境**（`scenario_key` 全局唯一） |")
    a("| 写不写缺点 | 不写 | 偶尔 | **必填** `limits`，至少一条硬限制 |")
    a("| 宣传与事实 | 照抄 | 照抄 | `claims_checked`：宣称 → 裁定 → 证据 |")
    a("| 失效处理 | 掉出阈值即消失 | 链接烂掉 | 标 `stale` 保留，附失效原因 |")
    a("| 给谁用 | 人 | 人 | **人 + Agent**（`catalog.json` + `find.py` 检索） |")
    a("")
    a("## 它长什么样：一条真实查询")
    a("")
    a("```console")
    a('$ python3 scripts/find.py "审稿意见不知道从哪写"')
    a(finder.render_hits(finder.search("审稿意见不知道从哪写", finder.catalog(), limit=1)))
    a("```")
    a("")
    a("命中靠处境词，不靠工具名——你不需要先知道它叫什么。能不能进来，由下面六条决定。")
    a("")
    a("## 收录门禁（六条，任一不过不进正文）")
    a("")
    a("1. **许可可判定**：无 LICENSE 或非商业许可 → 标 🔒 并在档案里写明后果，不静默收录。")
    a("2. **有可执行入口**：SKILL.md / CLI / MCP / 脚本；纯提示词堆砌或论文附件不算。")
    a("3. **场景互斥**：`scenario_key` 全局唯一；能与已有条目互换的，合并或拒绝。")
    a("4. **至少一条宣传经核对**：写进 `claims_checked`，允许裁定为 `false`，但必须写。")
    a("5. **近 12 个月有提交**：否则只能以 `stale` 入库。")
    a("6. **不碰红线**：盗版语料、默认白送未发表全文或审稿材料给陌生服务、无来源的“通过检测”承诺。核心功能必须外传时（例如单张图路径识别），`limits` 第一条须写明外传什么、发往哪里、代价多少。")
    a("")
    a("完整方法与复核流程见 [docs/methodology.md](docs/methodology.md)，提 PR 前读 [CONTRIBUTING.md](CONTRIBUTING.md)。")
    a("")
    a("## 我现在什么情况？")
    a("")
    for cat, label, hint in CATEGORY_ORDER:
        bucket = [e for e in entries if e["category"] == cat]
        if not bucket:
            continue
        a(f"### {label} · {hint}")
        a("")
        a("| 你的处境 | 档案 | 一道硬限制 |")
        a("|---|---|---|")
        for e in sorted(bucket, key=lambda e: e["scenario_key"]):
            mark = LICENSE_MARK[e["license_status"]]
            name = e["name"] if e["name"] != e["slug"] else f"`{e['slug']}`"
            a(
                f"| {one_line(e['scenario'], 60)} | [{name}]({e['_path']}){mark} | "
                f"{one_line(e['limits'][0], 62)} |"
            )
        a("")
    a("## 用命令行查，而不是靠记忆")
    a("")
    a("```bash")
    a('python3 scripts/find.py "审稿意见不知道从哪写"          # 按处境检索')
    a("python3 scripts/find.py show rebuttal-drafting          # 看完整档案")
    a("python3 scripts/find.py install rebuttal-drafting       # 只要安装步骤")
    a("python3 scripts/find.py list --category figures --json  # 机器可读")
    a("```")
    a("")
    a("`catalog.json` 是同一份数据的机器视图；Agent 直接读它，或用 `find.py --json` 查询。")
    a("")
    if flagged:
        a("## 许可需要你自己确认")
        a("")
        a("| 条目 | 许可 | 后果 |")
        a("|---|---|---|")
        for e in sorted(flagged, key=lambda e: e["slug"]):
            a(
                f"| [`{e['slug']}`]({e['_path']}) | {e['license']} | "
                f"{one_line(e.get('license_note', ''), 90)} |"
            )
        a("")
        a("🔒 的条目**能用但不能再分发**（或商用）；本仓库只记录事实，不代你承担许可风险。")
        a("")
    if stale:
        a("## 已停更 / 待复核")
        a("")
        a("| 条目 | 最后推送 | 状态 |")
        a("|---|---|---|")
        for e in sorted(stale, key=lambda e: e["last_push"]):
            a(f"| [`{e['slug']}`]({e['_path']}) | {e['last_push']} | {e['status']} |")
        a("")
        a("停更不等于不能用，但别指望它跟得上上游 API 变化。")
        a("")
    a("## 明确不收的")
    a("")
    a("被否掉的项目与被合并的候选记在 [appendix/rejected.md](appendix/rejected.md)，附拒绝理由——收录标准要能被质询。")
    a("")
    a("## 保鲜机制")
    a("")
    a(f"- `scripts/refresh.py` 每周核对 stars / 最后推送 / 归档状态，超过 12 个月无提交自动标 `stale`。")
    a(f"- 每条档案都有 `verified_by` 与 `verified_at`；超过 6 个月未复核会在档案顶部提示。")
    a("- 反馈用不了比推荐新条目更有价值：请用 `stale.yml` issue 模板，写清你的场景和实际结果；已确认的记录进 [docs/field-notes.md](docs/field-notes.md)。")
    a("- 反馈 SLA：48 小时内分类；能复现的 7 天内改档案，不能复现的把反证写进条目，两边可见。")
    a("")
    a("## 许可")
    a("")
    a("- 文档与档案文本：**CC BY 4.0**（署名即可转载，含改编）。")
    a("- 脚本：**MIT**。")
    a("- 本仓库不收录、不托管任何第三方代码；条目中的 `install` 只是指向上游的说明。")
    a("")
    a("---")
    a("")
    a("<sub>README 由 `scripts/build.py` 从 `entries/*.md` 生成，请勿手改。</sub>")
    return "\n".join(lines) + "\n"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--check", action="store_true", help="fail when outputs are stale")
    args = ap.parse_args()

    entries = load()
    readme = render_readme(entries)
    catalog = json.dumps(as_catalog(entries), ensure_ascii=False, indent=1) + "\n"

    if args.check:
        stale = []
        if not README.exists() or README.read_text(encoding="utf-8") != readme:
            stale.append("README.md")
        if not CATALOG.exists() or CATALOG.read_text(encoding="utf-8") != catalog:
            stale.append("catalog.json")
        if stale:
            print(f"✗ stale generated files: {', '.join(stale)} — run scripts/build.py", file=sys.stderr)
            return 1
        print(f"✓ README.md and catalog.json up to date ({len(entries)} entries)")
        return 0

    README.write_text(readme, encoding="utf-8")
    CATALOG.write_text(catalog, encoding="utf-8")
    print(f"✓ wrote README.md and catalog.json ({len(entries)} entries)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Validate every dossier under entries/.

Stdlib + PyYAML only, so it runs the same on a laptop and in CI.

    python3 scripts/validate.py            # structure + cross-entry rules
    python3 scripts/validate.py --links    # also HEAD-check every repo URL
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import pathlib
import re
import sys
import urllib.error
import urllib.request

import yaml

ROOT = pathlib.Path(__file__).resolve().parents[1]
ENTRIES = ROOT / "entries"
CATEGORIES = {
    "hypothesis": "选题与假说",
    "literature": "文献与调研",
    "writing": "动笔写作",
    "figures": "画图",
    "audit": "自查与核验",
    "submission": "投稿与返修",
    "presentation": "汇报与海报",
    "domain": "领域专用",
    "autonomy": "全自动科研",
}
STATUSES = {"active", "stale", "archived"}
LICENSE_STATUS = {"declared", "missing", "restricted"}
VERDICTS = {"true", "partial", "false", "unverified"}
OS_VALUES = {"any", "Linux", "macOS", "Windows"}
REQUIRED = [
    "slug", "name", "repo", "category", "category_label", "scenario_key",
    "scenario", "license", "license_status", "install", "os", "requires",
    "limits", "claims_checked", "stars", "last_push", "status",
    "verified_by", "verified_at",
]
SLUG_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
REPO_RE = re.compile(r"^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$")


def front_matter(path: pathlib.Path) -> tuple[dict, str]:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        raise ValueError("missing '---' front matter opener")
    end = text.find("\n---\n", 4)
    if end < 0:
        raise ValueError("missing '---' front matter closer")
    meta = yaml.safe_load(text[4:end])
    if not isinstance(meta, dict):
        raise ValueError("front matter is not a mapping")
    return meta, text[end + 5 :]


def is_date(value) -> bool:
    if isinstance(value, dt.date):
        return True
    if not isinstance(value, str):
        return False
    try:
        dt.date.fromisoformat(value)
        return True
    except ValueError:
        return False


def validate_entry(path: pathlib.Path, seen: dict[str, str]) -> list[str]:
    errs: list[str] = []
    rel = path.relative_to(ROOT)

    try:
        meta, body = front_matter(path)
    except (ValueError, yaml.YAMLError) as exc:
        return [f"{rel}: cannot parse front matter: {exc}"]

    for key in REQUIRED:
        if key not in meta:
            errs.append(f"{rel}: missing required key '{key}'")
    if errs:
        return errs

    unknown = set(meta) - set(REQUIRED) - {"license_note", "related"}
    if unknown:
        errs.append(f"{rel}: unknown keys {sorted(unknown)}")

    slug = meta["slug"]
    if not isinstance(slug, str) or not SLUG_RE.match(slug):
        errs.append(f"{rel}: slug must be kebab-case, got {slug!r}")
    elif slug != path.stem:
        errs.append(f"{rel}: slug {slug!r} != filename {path.stem!r}")

    if not REPO_RE.match(str(meta["repo"])):
        errs.append(f"{rel}: repo must be 'owner/name', got {meta['repo']!r}")

    cat = meta["category"]
    if cat not in CATEGORIES:
        errs.append(f"{rel}: unknown category {cat!r}")
    elif meta["category_label"] != CATEGORIES[cat]:
        errs.append(
            f"{rel}: category_label must be {CATEGORIES[cat]!r} for {cat!r}"
        )

    skey = meta["scenario_key"]
    if not SLUG_RE.match(str(skey)):
        errs.append(f"{rel}: scenario_key must be kebab-case, got {skey!r}")
    elif skey in seen:
        errs.append(
            f"{rel}: scenario_key {skey!r} already used by {seen[skey]} "
            "(entries must not be interchangeable)"
        )
    else:
        seen[skey] = str(rel)

    if not isinstance(meta["scenario"], str) or len(meta["scenario"]) < 8:
        errs.append(f"{rel}: scenario must be a sentence in first person")

    lic = meta["license"]
    lstat = meta["license_status"]
    if lstat not in LICENSE_STATUS:
        errs.append(f"{rel}: license_status must be one of {sorted(LICENSE_STATUS)}")
    elif lstat == "declared":
        if lic.strip().upper() in {"", "NONE", "NOASSERTION", "OTHER"}:
            errs.append(
                f"{rel}: license_status=declared needs a concrete license, got {lic!r}"
            )
    elif not str(meta.get("license_note", "")).strip():
        errs.append(f"{rel}: license_status={lstat} requires 'license_note'")

    for key in ("install", "verified_by"):
        if not str(meta[key]).strip():
            errs.append(f"{rel}: {key} must not be empty")

    os_list = meta["os"]
    if not isinstance(os_list, list) or not os_list:
        errs.append(f"{rel}: os must be a non-empty list")
    else:
        bad = [o for o in os_list if o not in OS_VALUES]
        if bad:
            errs.append(f"{rel}: unknown os values {bad}")
        if "any" in os_list and len(os_list) > 1:
            errs.append(f"{rel}: 'any' must be the only os value")

    req = meta["requires"]
    if not isinstance(req, list) or any(not isinstance(x, str) for x in req):
        errs.append(f"{rel}: requires must be a list of strings")

    limits = meta["limits"]
    if not isinstance(limits, list) or not limits:
        errs.append(f"{rel}: limits needs at least one hard limit")
    elif any(not isinstance(x, str) or len(x) < 4 for x in limits):
        errs.append(f"{rel}: every limit must be a sentence")

    claims = meta["claims_checked"]
    if not isinstance(claims, list):
        errs.append(f"{rel}: claims_checked must be a list")
    else:
        for i, c in enumerate(claims):
            if not isinstance(c, dict):
                errs.append(f"{rel}: claims_checked[{i}] must be a mapping")
                continue
            for k in ("claim", "verdict", "evidence"):
                if k not in c:
                    errs.append(f"{rel}: claims_checked[{i}] missing '{k}'")
            if c.get("verdict") not in VERDICTS:
                errs.append(f"{rel}: claims_checked[{i}].verdict invalid")

    if not isinstance(meta["stars"], int) or meta["stars"] < 0:
        errs.append(f"{rel}: stars must be a non-negative integer")
    if meta["status"] not in STATUSES:
        errs.append(f"{rel}: status must be one of {sorted(STATUSES)}")
    for key in ("last_push", "verified_at"):
        if not is_date(meta[key]):
            errs.append(f"{rel}: {key} must be an ISO date (YYYY-MM-DD)")

    related = meta.get("related") or {}
    if not isinstance(related, dict):
        errs.append(f"{rel}: related must be a mapping of slug -> reason")

    if len(body.strip().splitlines()) < 3:
        errs.append(f"{rel}: body is empty; add what it delivers and when not to use it")

    return errs


def check_related_targets(entries: dict[str, pathlib.Path]) -> list[str]:
    errs = []
    for slug, path in entries.items():
        meta, _ = front_matter(path)
        for target in (meta.get("related") or {}):
            if target not in entries:
                errs.append(f"{path.relative_to(ROOT)}: related target {target!r} has no entry")
    return errs


def check_links(entries: dict[str, pathlib.Path]) -> list[str]:
    errs = []
    for slug, path in sorted(entries.items()):
        meta, _ = front_matter(path)
        url = f"https://github.com/{meta['repo']}"
        req = urllib.request.Request(url, method="HEAD", headers={"User-Agent": "dossier-validate"})
        try:
            with urllib.request.urlopen(req, timeout=15) as resp:
                if resp.status >= 400:
                    errs.append(f"{path.relative_to(ROOT)}: {url} -> HTTP {resp.status}")
        except urllib.error.HTTPError as exc:
            errs.append(f"{path.relative_to(ROOT)}: {url} -> HTTP {exc.code}")
        except (urllib.error.URLError, TimeoutError) as exc:
            errs.append(f"{path.relative_to(ROOT)}: {url} -> {exc}")
    return errs


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--links", action="store_true", help="also HEAD-check repo URLs")
    args = ap.parse_args()

    paths = sorted(p for p in ENTRIES.glob("*.md") if not p.name.startswith("_"))
    if not paths:
        print("no entries found", file=sys.stderr)
        return 1

    seen: dict[str, str] = {}
    errors: list[str] = []
    index: dict[str, pathlib.Path] = {}
    for path in paths:
        errors += validate_entry(path, seen)
        try:
            index[front_matter(path)[0].get("slug", path.stem)] = path
        except (ValueError, yaml.YAMLError):
            pass

    errors += check_related_targets(index)
    if args.links:
        errors += check_links(index)

    if errors:
        print(f"✗ {len(errors)} problem(s) in {len(paths)} entries\n", file=sys.stderr)
        for e in errors:
            print(f"  - {e}", file=sys.stderr)
        return 1

    print(f"✓ {len(paths)} entries valid ({len(seen)} unique scenarios)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Refresh metadata (stars, last push, archived) for every dossier.

Uses the GitHub CLI when available (`gh repo view`), else the REST API with
GITHUB_TOKEN. Only these front-matter fields are touched; `verified_*` stays as
the human record of when the dossier content was actually read.

    python3 scripts/refresh.py            # dry run, prints a diff summary
    python3 scripts/refresh.py --write    # apply
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import pathlib
import re
import shutil
import subprocess
import urllib.request

import yaml

ROOT = pathlib.Path(__file__).resolve().parents[1]
ENTRIES = ROOT / "entries"
STALE_AFTER_DAYS = 365


def gh_meta(repo: str) -> dict:
    if shutil.which("gh"):
        proc = subprocess.run(
            ["gh", "repo", "view", repo, "--json", "stargazerCount,pushedAt,isArchived"],
            capture_output=True, text=True,
        )
        if proc.returncode == 0:
            data = json.loads(proc.stdout)
            return {
                "stars": data["stargazerCount"],
                "last_push": data["pushedAt"][:10],
                "archived": data["isArchived"],
            }
    req = urllib.request.Request(
        f"https://api.github.com/repos/{repo}",
        headers={"User-Agent": "dossier-refresh", "Accept": "application/vnd.github+json"},
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        data = json.load(resp)
    return {
        "stars": data["stargazers_count"],
        "last_push": (data.get("pushed_at") or "")[:10],
        "archived": bool(data.get("archived")),
    }


def set_field(front: str, key: str, value, quote: bool = True) -> str:
    text = f'"{value}"' if quote else str(value)
    return re.sub(rf"(?m)^{re.escape(key)}:.*$", f"{key}: {text}", front)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()

    today = dt.date.today()
    changes = 0
    for path in sorted(ENTRIES.glob("*.md")):
        if path.name.startswith("_"):
            continue
        text = path.read_text(encoding="utf-8")
        end = text.find("\n---\n", 4)
        meta = yaml.safe_load(text[4:end])
        try:
            live = gh_meta(meta["repo"])
        except Exception as exc:  # network, auth, deleted repo
            print(f"! {meta['slug']}: {exc}")
            continue

        try:
            age = (today - dt.date.fromisoformat(live["last_push"])).days
        except ValueError:
            age = 0
        status = "archived" if live["archived"] else ("stale" if age > STALE_AFTER_DAYS else "active")

        notes = []
        if live["stars"] != meta["stars"]:
            notes.append(f"stars {meta['stars']} -> {live['stars']}")
        if live["last_push"] != meta["last_push"]:
            notes.append(f"last_push {meta['last_push']} -> {live['last_push']}")
        if status != meta["status"]:
            notes.append(f"status {meta['status']} -> {status}")
        if not notes:
            continue

        changes += 1
        print(f"{meta['slug']}: " + "; ".join(notes))
        if args.write:
            front = text[:end]
            front = set_field(front, "stars", int(live["stars"]), quote=False)
            front = set_field(front, "last_push", live["last_push"])
            front = set_field(front, "status", status)
            path.write_text(front + text[end:], encoding="utf-8")

    if not changes:
        print("all metadata current")
    elif not args.write:
        print(f"\n{changes} entries out of date — rerun with --write, then scripts/build.py")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

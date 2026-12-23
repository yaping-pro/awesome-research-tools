# Awesome Research Tools (English)

[中文](README.md) · **English**

Scenario-first, verification-first index of agent skills and tools for research — **31 hand-verified entries** covering hypothesis framing, literature discovery, drafting, figures, self-audit, submission/rebuttal, talks and posters, plus domain tooling (3D Slicer, Fiji/ImageJ, OriginPro, biomedical MCP servers) and one fully autonomous pipeline.

Most awesome lists answer “what exists?”. This one answers three questions per entry:

1. **What situation am I in?** Every dossier is bound to a globally unique `scenario_key`; two entries may never solve the same situation.
2. **What hard limits will bite me?** `limits` is mandatory and must contain a real trap (OS lock-in, paid software, bitmap-only output, stale repo), not a disclaimer.
3. **Which marketing claims are untrue?** `claims_checked` records claim → verdict (`true` / `partial` / `false` / `unverified`) → evidence (file, line, issue number, paper sentence).

The index content is in Chinese, because the target users are Chinese-speaking researchers; the data layer is machine-readable so agents can use it directly.

## Use it from an agent

```bash
python3 scripts/find.py find "review comments, no idea where to start"   # English keywords work too
python3 scripts/find.py show rebuttal-drafting
python3 scripts/find.py install rebuttal-drafting
python3 scripts/find.py list --category figures --json
```

`catalog.json` holds the same data with English keys — feed it to an agent, or point it at the schema in `entries/_schema.json`.

## How entries are admitted

Six gates (see [methodology](methodology.md)): determinable license, an executable entry point (skill / CLI / MCP), scenario uniqueness, at least one verified claim, a commit within 12 months, and no piracy or detection-evasion red lines. Entries without a LICENSE are admitted only with a 🔒 marker and an explicit consequence note.

## Maintaining

- `scripts/validate.py` — schema, cross-entry uniqueness, optional `--links`
- `scripts/build.py` — regenerates `README.md` + `catalog.json`; `--check` fails on drift
- `scripts/refresh.py` — weekly metadata refresh, marks entries `stale` after 12 months
- CI runs all three; PRs that hand-edit generated files are rejected

## License

Docs and entries: **CC BY 4.0**. Scripts: **MIT**. No third-party code is vendored here; `install` fields only point upstream.

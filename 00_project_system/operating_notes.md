# Operating notes

Standing repo, build, and memory conventions for `Colorado-Startups/photon-mountain` (public since `2026-11-12`).

## Repository and workflow rules

| Area | Convention | Source of truth |
| --- | --- | --- |
| **GitHub repo** | Public `Colorado-Startups/photon-mountain` with branch protection rulesets, `DCO` sign-off (`git commit -s`), `voice-check`, `secret-scan`, and Bastion CI (`ci / ci-ok`) | [Repository](https://github.com/Colorado-Startups/photon-mountain), [Project #7](https://github.com/orgs/Colorado-Startups/projects/7) |
| **Editing path** | Never commit directly to `main`. Branch from `main`, run fast local checks (`< 30s`), review at head SHA, and squash-merge. | [`CONTRIBUTING.md`](../CONTRIBUTING.md), [Weekly Triage](process/weekly-triage.md) |
| **Hooks** | Enable `.githooks/pre-commit` once per clone via `git config core.hooksPath .githooks`; `pm-guard-bypass.sh` blocks `--no-verify` for Claude | [`.githooks/pre-commit`](../.githooks/pre-commit) |
| **Work queue** | Features and improvements track on [Project Board #7](https://github.com/orgs/Colorado-Startups/projects/7) and `tasks.md`; bugs and defects track in [GitHub Issues](https://github.com/Colorado-Startups/photon-mountain/issues) | [`tasks.md`](tasks.md), [`task_protocol.md`](task_protocol.md) |

## Compute and build rules

| Task type | Where it runs | Entry / check |
| --- | --- | --- |
| **Fast lint & parity checks (`< 30s`)** | Local workstation or CI short job (stdlib Python only) | `voice_lint.py`, `brand_tokens.py --self-test`, `marker_parity.py` |
| **Live site & Worker (`photonmountain.co`)** | Hosted in [`Colorado-Startups/website`](https://github.com/Colorado-Startups/website) | Unified `@cs/region` Astro + MCP build and Worker deploy |
| **Infographic & comparison-map builds** | Hosted cloud runner only (never build heavy PDF/matplotlib renders on the MacBook Air, per Paul `2026-11-02`) | `gh workflow run cloud-test.yml` via [`.github/cloud-test.json`](../.github/cloud-test.json) and [`BUILD.md`](../03_deliverables/infographics/BUILD.md) |

```mermaid
flowchart LR
  EDIT["Map edit"] --> MP["marker_parity.py<br/>4 corridor atlas files (53 markers)"]
  INF["Infographic / SV map edit"] --> MV["photon_mountain_map_verify.py<br/>Silicon Valley comparison geometry only"]
  VIS["Vision HTML edit"] --> VB["photon_mountain_vision_build.py --check<br/>Label bounds & token hex scan"]
```

## Memory conventions

Repo files are canonical truth; session memory is recall only.

| Rule | Stores | Never stores |
| --- | --- | --- |
| **Scope** | Durable orientation facts, domain names, locked architecture and governance decisions | Corridor claims/figures (live in `02_substance/`), drafts, or active task lists (live in `tasks.md` / Project `#7`) |
| **Cadence** | Update at task close-out only when a durable decision changed or an existing note proved wrong | Speculative claims or unverified statuses |

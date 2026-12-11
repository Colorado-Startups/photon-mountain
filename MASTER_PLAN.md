# Photon Mountain · Master Plan

*Phase roadmap for Colorado's computing-with-light corridor brand (`00_project_system/tasks.md`, [Project Board #7](https://github.com/orgs/Colorado-Startups/projects/7), and [Wiki](https://github.com/Colorado-Startups/photon-mountain/wiki) hold live execution).*

## Mission

Silicon Valley was named for the material of the last computing era. **Photon Mountain** names Colorado's Front Range corridor across Boulder, Golden, Arvada, and Denver building the next computing era with light. Every deliverable ships through verified sources, voice checks, and locked tokens, and remains strictly separate from the spun-out Colorado AI policy project (`TRANSFER_PLAN.md`).

## Roadmap flow (Phases A to F shipped)

```mermaid
flowchart LR
  PA["Phase A · Done<br/>Repo & CI Gates"] --> PB["Phase B · Done<br/>Substance & Roster Verified"]
  PB --> PD["Phase D · Done<br/>Public Repo & CC0 1.0"]
  PD --> PE["Phase E · Skipped<br/>Skills Stay in Repo"]
  PD --> PF["Phase F · Live<br/>photonmountain.co + MCP"]
  PC["Phase C · Deferred<br/>Editorial Cadence"] -.-> PB
```

## Phase ledger

| Phase | Milestone | Outcome & proof | Date |
| --- | --- | --- | --- |
| **A** | Version control & gates | Public repo under `Colorado-Startups` with `.githooks`, `.claude/hooks/`, `voice-check`, and Bastion CI (`#39`, `#53`) | `2026-09-22` (CI v7.2) |
| **B** | Substance verification | All `02_substance/` docs re-searched with honesty guardrails; `58`-row roster check closed (`10-08`) and delta-verified (`11-12`, `11-16`) | `2026-11-16` |
| **C** | Deliverable cadence | Deferred while web publishing runs through `photonmountain.co` and synced open data | Deferred |
| **D** | Go public & CC0 license | Repo opened to contributors (`#19`). Owned content is `CC0 1.0` (`LICENSE`), code is `0BSD`, and map points are `ODbL 1.0`. | `2026-11-12` |
| **E** | Standalone plugin | Recorded skip: Cowork does not load repo `.claude/skills/`, while local hooks and CI load them directly from git | `2026-10-08` |
| **F** | Web site & MCP launch | Live Astro site + Cloudflare Worker at [`photonmountain.co`](https://photonmountain.co), `11`-tool `/mcp`, `53`-marker `/map/`, daily `sync-cs-data.yml`, `92 sq mi` (`9`-road) loop (`#140`, `#148`) | `2026-12-11` |

## Architecture decisions (locked)

| Decision | Reason | Reversible where |
| --- | --- | --- |
| Astro static site (`site/`) + Cloudflare Worker | Matches Colorado Startups siblings; `$0` free tier with rate-limited `/mcp` (`60 req/60s`) | `site/wrangler.jsonc` |
| Single data truth (`data/cs-regions.json`, `02_substance/`, `03_deliverables/maps/`) | `marker_parity.py`, `vitest`, and `sync-cs-data.yml` prevent multi-copy drift | `site/src/data/` |
| Zero hardcoded brand tokens | `04_tools/brand_tokens.py` feeds deliverables, `--emit`, and `--self-test` against `01_doctrine/brand_identity.md` | `04_tools/brand_tokens.py` |
| US Census `9`-road loop (`92 sq mi`, `0.97x` SV) | Keeps boundary `<= 100 sq mi` and synced byte-identically with `coloradostartups.org/data/regions.json` (`website#255`) | `data/cs-regions.json`, `03_deliverables/maps/` |
| Three-clocks & AI honesty guardrails | Separates operating today vs targeted `2026` vs horizon; AI art keeps provenance (`art/` / `brand.lock.json`) | [`02_substance/corridor_facts_and_sources.md`](02_substance/corridor_facts_and_sources.md) |

## Active follow-ups (single source of truth)

| What | Where tracked |
| --- | --- |
| **Features & improvements** (ordered `P0` to `P3`) | [Project Board #7](https://github.com/orgs/Colorado-Startups/projects/7) and [`00_project_system/tasks.md`](00_project_system/tasks.md) |
| **Bugs & build defects** (off-board issues) | [GitHub Issues](https://github.com/Colorado-Startups/photon-mountain/issues) |
| **Live overview & KPIs** | [Photon Mountain Wiki](https://github.com/Colorado-Startups/photon-mountain/wiki) and [Quality Scorecard](https://colorado-startups.github.io/photon-mountain/) |

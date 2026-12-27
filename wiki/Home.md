<img src="https://raw.githubusercontent.com/Colorado-Startups/brand/v5.12.0/dist/crests/photon-mountain-512.png" alt="Photon Mountain crest: a dragon" width="96">

# Photon Mountain Wiki

```mermaid
%%{init: {"theme":"base","themeVariables":{"primaryColor":"#FAF3DD","primaryTextColor":"#001970","primaryBorderColor":"#001970","lineColor":"#001970","textColor":"#001970"}}}%%
flowchart LR
  CS["regions.json<br/>US Census 8-road loop"] --> ASTRO["Colorado-Startups/website<br/>@cs/region"]
  MAPS["03_deliverables/maps/<br/>53 OSM markers (ODbL)"] --> PAGES["GitHub Pages<br/>/map/ + /quality/"]
  WIKI["wiki/<br/>Home + Sidebar"] -->|wiki.yml on main| GHW["GitHub Wiki"]
  ASTRO --> LIVE["photonmountain.co + /mcp"]
```

[![Map of Photon Mountain: eight-road loop covering 97 sq mi](https://coloradostartups.org/maps/photon-mountain.svg)](https://photonmountain.co/map/)

## KPIs and live rank

| Metric | Value | Source |
| --- | --- | --- |
| Live domain | [`photonmountain.co`](https://photonmountain.co) (`HTTP/2 200`, `0` `noindex`) | Cloudflare Worker |
| Footprint and loop | `97 sq mi`, `1.02x` SV, `27.3 mi` span, `202` vertices, `8` US Census TIGERweb roads | [`website#601`](https://github.com/Colorado-Startups/website/pull/601) (`70a06a2`), [`#166`](https://github.com/Colorado-Startups/photon-mountain/pull/166) (`2587a1e`) |
| Core cities | Boulder, Golden, Arvada, Denver | [`regions.json`](https://coloradostartups.org/data/regions.json) |
| Region Games tally | `#1` of `6` regions (`85` startups, `55` investors, `32` events, `249` resources) | [`coloradostartups.org/regions/photon-mountain/`](https://coloradostartups.org/regions/photon-mountain/) |
| Corridor coverage | `47` companies, `8` research anchors, `53` mapped OSM sites | [`02_substance/`](https://github.com/Colorado-Startups/photon-mountain/tree/main/02_substance), [`03_deliverables/maps/`](https://github.com/Colorado-Startups/photon-mountain/tree/main/03_deliverables/maps) |
| MCP and discovery | [`photonmountain.co/mcp`](https://photonmountain.co/mcp) (`11` tools), `llms.txt`, JSON feeds | [`Colorado-Startups/website`](https://github.com/Colorado-Startups/website) |
| Brand | [`brand@v5.12.0`](https://github.com/Colorado-Startups/brand/releases/tag/v5.12.0), dragon crest, `#001970` Navy, `#FFD100` Aspen Gold | [`brand.lock.json`](https://github.com/Colorado-Startups/photon-mountain/blob/main/brand.lock.json) |

## How to edit this wiki

| Step | Detail |
| --- | --- |
| Source | Edit Markdown under [`wiki/`](https://github.com/Colorado-Startups/photon-mountain/tree/main/wiki) via pull request |
| Publish | [`.github/workflows/wiki.yml`](https://github.com/Colorado-Startups/photon-mountain/blob/main/.github/workflows/wiki.yml) mirrors `wiki/` on merge to `main` |
| Direct edits | Restricted to collaborators; PRs keep pages versioned and linted |

## Work routing and board status

```mermaid
%%{init: {"theme":"base","themeVariables":{"primaryColor":"#FAF3DD","primaryTextColor":"#001970","primaryBorderColor":"#001970","lineColor":"#001970","textColor":"#001970"}}}%%
flowchart LR
  F["Features and improvements"] --> B["Project #7<br/>0 Next · 2 Ideas · 23 Done"]
  E["Bugs and quick fixes"] --> I["GitHub Issues<br/>0 Open"]
```

| Priority | Lane | Card | Scope |
| --- | --- | --- | --- |
| `P3` | `Ideas` | Art: sort infographics for FIBO `2.0` | Split charts vs illustrations (migrated from [issue 132](https://github.com/Colorado-Startups/photon-mountain/issues/132)) |
| `P3` | `Ideas` | Expand CPIA roster and watchlist | Parse CPIA directory and verify via CO SoS |
| `P0` to `P2` | `Done` (`23`) | Mirror, Brand `v5`, boundary, Felt retirement | `wiki.yml` mirror, `PR #169` (`v5.12.0`), `PR #166` (`97 sq mi`), Hero Agents |

No open GitHub Issues as of `2026-12-27` (closed history in [Issues](https://github.com/Colorado-Startups/photon-mountain/issues?q=is%3Aissue+is%3Aclosed)).

## Canonical docs

| Document | Covers |
| --- | --- |
| [`README.md`](https://github.com/Colorado-Startups/photon-mountain#readme) | Overview, KPIs, folder map, licenses |
| [`MASTER_PLAN.md`](https://github.com/Colorado-Startups/photon-mountain/blob/main/MASTER_PLAN.md) | Phases A to F and architecture decisions |
| [`project_context.md`](https://github.com/Colorado-Startups/photon-mountain/blob/main/project_context.md) | Five-minute context and Three Clocks |
| [`00_project_system/tasks.md`](https://github.com/Colorado-Startups/photon-mountain/blob/main/00_project_system/tasks.md) | Work queue synced with [`Project #7`](https://github.com/orgs/Colorado-Startups/projects/7) |
| [`03_deliverables/maps/README.md`](https://github.com/Colorado-Startups/photon-mountain/blob/main/03_deliverables/maps/README.md) | `8`-road Census ring and `53`-marker atlas |
| [`CONTRIBUTING.md`](https://github.com/Colorado-Startups/photon-mountain/blob/main/CONTRIBUTING.md), [`SECURITY.md`](https://github.com/Colorado-Startups/photon-mountain/blob/main/SECURITY.md), [`THREAT-MODEL.md`](https://github.com/Colorado-Startups/photon-mountain/blob/main/THREAT-MODEL.md), [`SUPPORT.md`](https://github.com/Colorado-Startups/photon-mountain/blob/main/SUPPORT.md) | Setup, security posture, threat matrix, support |
| [`LICENSING.md`](https://github.com/Colorado-Startups/photon-mountain/blob/main/LICENSING.md) | `CC0 1.0`, `0BSD`, `ODbL 1.0`, exceptions |

## Next pickup

| Track | Item | Where |
| --- | --- | --- |
| `P3 Ideas` | FIBO `2.0` infographic split or CPIA roster check | [`Project #7`](https://github.com/orgs/Colorado-Startups/projects/7) |
| Attribution | Built jointly by Colorado Startups and Colorado Compute | [`coloradostartups.org`](https://coloradostartups.org/regions/photon-mountain/) |

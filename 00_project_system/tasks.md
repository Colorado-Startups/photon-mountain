# Tasks

*Work queue for Photon Mountain, synchronized with [Project Board #7](https://github.com/orgs/Colorado-Startups/projects/7) (features and improvements) and [GitHub Issues](https://github.com/Colorado-Startups/photon-mountain/issues) (bugs, errors, and quick fixes). Lifecycle: [`task_protocol.md`](task_protocol.md).*

```mermaid
flowchart LR
  FEAT["Features & Improvements<br/>Board #7 (3 Next · 2 Ideas · 27 Done)"] --> REV["Gate & PR Review<br/>voice · parity · tokens · CI · SHA review"]
  BUG["Bugs & Quick Fixes<br/>GitHub Issues (6 Open P1 to P3)"] --> REV
  REV --> DONE["Done<br/>Project #7 + Closed Issues + tasks.md"]
```

## Active queue ([Project Board #7](https://github.com/orgs/Colorado-Startups/projects/7), Features & Improvements)

| Priority | Column | Card | Scope |
| --- | --- | --- | --- |
| `P1` | `Next` | Sync `photonmountain.co` local events, startups, and `/mcp` feed with Region Games | Align explorer, scorecard (`data/cs-regions.json`), and `/mcp` discovery with `coloradostartups.org` |
| `P2` | `Next` | Update external [Felt map](https://felt.com/map/Photon-Mountain-the-corridor-built-with-light-OSOsyDNWTDe1acx9BDkkJ4D) to `9`-road `92 sq mi` boundary & `Rev 7z`/`8a` notes | Update display boundary (`felt_boundary.geojson`) and `11` verified marker notes (migrated `#150`) |
| `P2` | `Next` | Brand `v5` rollout: dragon crest, white/gold palette, pinned `brand.lock.json`, tooling | Replace Summit Sun, `var(--ink)` dark grounds, and `#000` shadows; wire `brand_tokens.py` and tooling (consolidates `#122`, `#123`, `#125`–`#127`) |
| `P3` | `Ideas` | Art: sort infographics into data and illustration for a FIBO `2.0` redo | Split `photon_mountain.html` and build script into code charts vs FIBO `2.0` scenes (migrated `#132`) |
| `P3` | `Ideas` | Expand corridor company roster from CPIA directory and section `10` watchlist | Parse JS-loaded CPIA directory and verify [`02_substance/colorado_photonics_companies.md`](../02_substance/colorado_photonics_companies.md) watchlist via CO SoS |

## Open bugs and quick fixes ([GitHub Issues](https://github.com/Colorado-Startups/photon-mountain/issues), Off-Board)

| Priority | Type | Issue | Fix |
| --- | :---: | --- | --- |
| `P1` | `Bug` | [`#153`](https://github.com/Colorado-Startups/photon-mountain/issues/153) | Resolve `6` open Dependabot alerts (`cross-spawn` critical/high, `css-what` medium) in `package-lock.json` |
| `P1` | `Task` | [`#141`](https://github.com/Colorado-Startups/photon-mountain/issues/141) | Harden `allowedHostsFor` in `site/src/mcp/server.ts` to `.coloradostartups.workers.dev` |
| `P2` | `Bug` | [`#124`](https://github.com/Colorado-Startups/photon-mountain/issues/124) | Remove `5` remaining `"in collaboration with Colorado AI"` lines across infographic HTML and build scripts |
| `P2` | `Task` | [`#142`](https://github.com/Colorado-Startups/photon-mountain/issues/142) | Add `Gemini Image Generation (Google)` to artwork row in `LICENSING.md#L13` |
| `P3` | `Bug` | [`#152`](https://github.com/Colorado-Startups/photon-mountain/issues/152) | Adjust `SEEL` (`r=10.0`) and `SEEC` marker spacing in `03_deliverables/infographics/photon_mountain_vision_build.py` |
| `P3` | `Bug` | [`#32`](https://github.com/Colorado-Startups/photon-mountain/issues/32) | Close `3` small map error-notice and null-geometry CI gaps in `03_deliverables/maps/index.html` |

## Done ledger

| Date | Milestone | Outcome & canonical record |
| --- | --- | --- |
| `2026-12-11` | **Board `#7`, Issues & Wiki consolidation** | Separated Features (`Board #7`: `32` visual cards, `0` bugs) from Bugs/Fixes (`6` visual Issues `#153`, `#141`, `#124`, `#142`, `#152`, `#32`); updated visual Wiki `Home` + `_Sidebar` |
| `2026-12-11` | **Docs consolidation & `cs-regions.json` sync (`#149`)** | Deleted spent GitHub setup and system plans, synced `data/cs-regions.json`, and updated docs visually (`PR #149`, `9282912`, closes `#147`) |
| `2026-12-11` | **Boundary loop -> North Broadway & W Colfax (`#148`)** | Synced `website#255` (`a1bd813`): `9` roads, `92 sq mi`, `27.3 mi` span, `0.97x` SV, `212`-vertex ring, `53` markers (`PR #148`, `a26e8ea`, closes `#151`) |
| `2026-12-10` | **Apex launch, sync & map figures (`#137`..`#146`)** | Shipped `photonmountain.co`, `11`-tool `/mcp`, `7`-app `/ai/`, `sync-cs-data.yml`, enabled Wiki, synced `/map/` stats (`#144`/`#146`, credit `Beehtrix`), fixed `MapPoster` attribution (`#143`) |
| `2026-11-16` | **Roster delta & legal flags** | Delta-verified `19` rows in `02_substance/colorado_photonics_companies.md` and settled ASD (`excluded`) + Lever Photonics (`watchlist`) via CO SoS |
| `2026-11-12` | **Public launch (`PT-9`) & `CC0 1.0` relicense** | Opened public repo (`#19`), rulesets, `DCO`, and Bastion CI (`#39`, `#53`); licensed owned content `CC0 1.0` / `0BSD` (`LICENSING.md`) |
| `2026-10-08` | **Pre-commit tests, roster audit & `PT-7` skip** | Added `.githooks/pre-commit --self-test` (`7` fixtures), audited all `58` roster rows (`02_substance/`), documented Cowork account-skill behavior (`PT-7` skip) |
| `2026-09-22` | **Felt map, vision infographic, `PT-6`, `PT-8` base** | Published `53` markers on Felt (`Rev 7x`), built `photon_mountain_vision_build.py`, extracted `7` brand fonts + `brand_tokens.py` (`--self-test`), migrated `.claude/skills/`, created repo |
| `2026-07-06` | **Substance reframed (`PT-5`) & `Rev 7w` fact gate** | Rewrote Colorado AI seeds into corridor substance (`02_substance/`), fact-checked map notes (`Rev 7l-7w`) across `53` dots |
| `2026-07-05` | **Foundations (`PT-1`..`PT-4`), map, spin-out** | Locked `01_doctrine/brand_identity.md` (`"Build with light."`, Summit Sun), `voice.md`, `03_deliverables/maps/MAP_NOTES.md`, project system (`PT-2`), and Colorado AI separation (`TRANSFER_PLAN.md`) |

# Tasks

*Work queue for Photon Mountain, synchronized with [Project Board #7](https://github.com/orgs/Colorado-Startups/projects/7) and [GitHub Issues](https://github.com/Colorado-Startups/photon-mountain/issues). Lifecycle: [`task_protocol.md`](task_protocol.md).*

```mermaid
flowchart LR
  ACT["Active / Next<br/>Board #7 (P1 -> P2)"] --> REV["Gate & PR Review<br/>voice · parity · tokens · CI · SHA review"]
  REV --> DONE["Done<br/>Project #7 + tasks.md ledger"]
  IDEA["Ideas / Backlog<br/>Board #7 (P3)"] -.-> ACT
  BUG["Bugs & Fixes<br/>GitHub Issues (off-board)"] --> REV
```

## Active queue (synced to Project Board #7)

| Priority | Column | Item | Scope |
| --- | --- | --- | --- |
| `P1` | `Next` | [`#141`](https://github.com/Colorado-Startups/photon-mountain/issues/141) | Harden `allowedHostsFor` in `site/src/mcp/server.ts` to `.coloradostartups.workers.dev` |
| `P1` | `Next` | Board `#7` Draft Card | Sync `photonmountain.co` local events, startups, and `/mcp` feed with Region Games |
| `P2` | `Next` | [`#150`](https://github.com/Colorado-Startups/photon-mountain/issues/150) | Update live [Felt map](https://felt.com/map/Photon-Mountain-the-corridor-built-with-light-OSOsyDNWTDe1acx9BDkkJ4D) to `9`-road `92 sq mi` boundary plus `Rev 7z` and `Rev 8a` marker notes |
| `P2` | `Next` | [`#142`](https://github.com/Colorado-Startups/photon-mountain/issues/142) | Update `LICENSING.md` artwork row to include Gemini Image Generation (Google) |
| `P2` | `Next` | [`#125`](https://github.com/Colorado-Startups/photon-mountain/issues/125) | Retire Summit Sun for the dragon crest in build deliverables; move palette to white and gold (`brand.lock.json`) |
| `P2` | `Next` | [`#126`](https://github.com/Colorado-Startups/photon-mountain/issues/126) | Migrate `04_tools/brand_tokens.py` from hand-copied tokens to pinned `brand.lock.json` |
| `P2` | `Next` | [`#127`](https://github.com/Colorado-Startups/photon-mountain/issues/127) | Update `pm-design-check`, Cowork instructions, and PR template for the current palette |

## Ideas and open bugs

| Priority | Track | Item | Scope |
| --- | --- | --- | --- |
| `P3` | `Ideas` (Board `#7`) | [`#132`](https://github.com/Colorado-Startups/photon-mountain/issues/132) | Sort infographics into data and illustration for a FIBO `2.0` redo |
| `P3` | `Ideas` (Board `#7`) | Board `#7` Draft Card | Expand [`02_substance/colorado_photonics_companies.md`](../02_substance/colorado_photonics_companies.md) from the JS-loaded CPIA member directory and section `10` watchlist |
| `P3` | `Ideas` (Board `#7`) | [`#122`](https://github.com/Colorado-Startups/photon-mountain/issues/122), [`#123`](https://github.com/Colorado-Startups/photon-mountain/issues/123), [`#124`](https://github.com/Colorado-Startups/photon-mountain/issues/124) | Clean remaining build leftovers (`var(--ink)` dark grounds, `#000` map shadows, old Colorado AI attribution lines) |
| `P3` | `Ideas` (Board `#7`) | [`#32`](https://github.com/Colorado-Startups/photon-mountain/issues/32) | Close three small map-page error-notice gaps from `PR #31` |
| `P3` | `Bug` (Off-board) | [`#152`](https://github.com/Colorado-Startups/photon-mountain/issues/152) | Adjust `SEEL` / `SEEC` marker spacing in `03_deliverables/infographics/photon_mountain_vision_build.py` (flagged on `PR #148`) |

## Done ledger

| Date | Milestone | Outcome & canonical record |
| --- | --- | --- |
| `2026-12-11` | **Docs consolidation & `cs-regions.json` sync** | Deleted spent GitHub setup and system plans. Synced `data/cs-regions.json` and made docs visual (closes `#147`). |
| `2026-12-11` | **Boundary loop -> North Broadway & W Colfax (`#148`)** | Synced `website#255` (`a1bd813`): `9` roads, `92 sq mi`, `27.3 mi` span, `0.97x` SV, `212`-vertex ring, `53` markers (`PR #148`, `a26e8ea`, closes `#151`). |
| `2026-12-10` | **Apex launch, sync & map figures (`#137`..`#146`)** | Shipped `photonmountain.co`, `11`-tool `/mcp`, `7`-app `/ai/`, `sync-cs-data.yml`, enabled Wiki, triaged Board `#7`, synced `/map/` stats (`#144`/`#146`, credit `Beehtrix`), fixed `MapPoster` attribution (`#143`) |
| `2026-11-16` | **Roster delta & legal flags** | Delta-verified `19` rows in `02_substance/colorado_photonics_companies.md` and settled ASD (`excluded`) + Lever Photonics (`watchlist`) via CO SoS |
| `2026-11-12` | **Public launch (`PT-9`) & `CC0 1.0` relicense** | Opened public repo (`#19`), rulesets, `DCO`, and Bastion CI (`#39`, `#53`). Licensed owned content `CC0 1.0` / `0BSD` (`LICENSING.md`). |
| `2026-10-08` | **Pre-commit tests, roster audit & `PT-7` skip** | Added `.githooks/pre-commit --self-test` (`7` fixtures), audited all `58` roster rows (`02_substance/`), documented Cowork account-skill behavior (`PT-7` skip) |
| `2026-09-22` | **Felt map, vision infographic, `PT-6`, `PT-8` base** | Published `53` markers on Felt (`Rev 7x`), built `photon_mountain_vision_build.py`, extracted `7` brand fonts + `brand_tokens.py` (`--self-test`), migrated `.claude/skills/`, created `Colorado-Startups/photon-mountain` |
| `2026-07-06` | **Substance reframed (`PT-5`) & `Rev 7w` fact gate** | Rewrote Colorado AI seeds into corridor substance (`02_substance/`), fact-checked map notes (`Rev 7l-7w`) across `53` dots |
| `2026-07-05` | **Foundations (`PT-1`..`PT-4`), map, spin-out** | Locked `01_doctrine/brand_identity.md` (`"Build with light."`, Summit Sun), `voice.md`, `03_deliverables/maps/MAP_NOTES.md`, project system (`PT-2`), and Colorado AI separation (`TRANSFER_PLAN.md`) |

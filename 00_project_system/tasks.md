# Tasks

*Work queue for Photon Mountain, synchronized with [Project Board #7](https://github.com/orgs/Colorado-Startups/projects/7) (features and improvements) and [GitHub Issues](https://github.com/Colorado-Startups/photon-mountain/issues) (bugs, errors, and quick fixes). Lifecycle: [`task_protocol.md`](task_protocol.md).*

```mermaid
flowchart LR
  FEAT["Features & Improvements<br/>Board #7 (0 Next · 0 Ideas · 35 Done)"] --> REV["Gate & PR Review<br/>voice · parity · tokens · CI · SHA review"]
  BUG["Bugs & Quick Fixes<br/>GitHub Issues (0 Open)"] --> REV
  REV --> DONE["Done<br/>Project #7 + Closed Issues + tasks.md"]
```

## Active queue ([Project Board #7](https://github.com/orgs/Colorado-Startups/projects/7), Features & Improvements)

No open `Next` or `Ideas` cards as of `2026-12-30`. The optional FIBO `2.0` infographic render (`1` ridge call, or `4` calls with pillar vignettes) waits on Paul's explicit yes and credit estimate per [`03_deliverables/infographics/BUILD.md`](../03_deliverables/infographics/BUILD.md).

## Open bugs and quick fixes ([GitHub Issues](https://github.com/Colorado-Startups/photon-mountain/issues), Off-Board)

No open issues as of `2026-12-30` (`#174`, `#124`, `#142`, `#152`, and `#32` closed in December 2026).

## Done ledger

| Date | Milestone | Outcome & canonical record |
| --- | --- | --- |
| `2026-12-30` | **Wiki sync & `#174`/`#176` closeout** | Synced `wiki/Home.md` with `PR #177` (`v6.1.0`), `PR #175` (`Photonic Computer` links), and `PR #176` (`claude-code-action` `v1.0.298`); closed `#174` as completed |
| `2026-12-30` | **Brand `v6.1.0` lock sync & 7-region connector links** | Bumped `brand.lock.json` and vendored `tokens.json` to `Colorado-Startups/brand@v6.1.0` (`ec0ea29`, Decisions 151 to 154; `61797e5`, Decisions 155 and 156; docs head `f52e518`). Updated connector footer links (`plasma-prairie-connector`, `fluxon-ridge-connector`), `README.md` / `wiki/Home.md` (`#1` of `7` regions), doctrine, and deliverables (`$0.00` spend) |
| `2026-12-27` | **Photonic Computer OSS project launched** | Cross-linked [`Colorado-Startups/photonic-computer`](https://github.com/Colorado-Startups/photonic-computer), its [3D explorer](https://colorado-startups.github.io/photonic-computer/), and [Project Board #65](https://github.com/orgs/Colorado-Startups/projects/65) from `README.md` |
| `2026-12-27` | **Infographic Decision `73` sort & `claude-review` comment sync** | Sorted `photon_mountain.html` and `photon_mountain_build.py` in `BUILD.md` and source comments (code vs. FIBO `2.0` ridge and optional vignettes). Updated `.github/workflows/claude-review.yml:3` from `v1.0.291` to `v1.0.296`. |
| `2026-12-27` | **CPIA directory & section `10` watchlist pass** | Reconciled all `65` live CPIA members and CO SoS records: added `5` companies (`71` total, `48` core/ring), moved `3` to sections `8` and `9`, updated Blue Canyon (`MDA Space USA`, `2026-11-27`) and Coherent A&D (`2025-09-02`) |
| `2026-12-27` | **Automated Visual Wiki Mirror (`wiki.yml` & visual `wiki/`)** | Added Bastion `wiki.yml` (`contents: write` on `wiki` job). Mirrored Brand `v5` (`v5.12.0`) `wiki/` pages synced to `README.md` KPIs. Updated `THREAT-MODEL.md`, `SECURITY.md`, `quality/targets/docs.json`, `README.md`, and `CLAUDE.md` |
| `2026-12-27` | **Brand `v5` rollout (`brand.lock.json` `v5.12.0`)** | Replaced Summit Sun, `var(--ink)` dark grounds, and `#000` shadows with the white dragon crest and light-only `#001970` / `#FFD100` Prism palette; wired `04_tools/brand_tokens.py` to pinned `tokens.json`; updated doctrine, deliverables, maps, `pm-design-check`, Cowork instructions, and PR template (consolidates `#122`, `#123`, `#125`-`#127`) |
| `2026-12-27` | **Retire external Felt map & stale map exports (`Rev 10a`)** | Archived Board `#7` Felt card, removed `felt_boundary.geojson` and `corridor_ring_latlng.json`, and repointed `photon_mountain_vision.html` and docs to `photonmountain.co/map/` (Webseidon 3D) |
| `2026-12-27` | **Boundary loop -> CO-72 to I-70 (`Rev 10`)** | Synced `website#601` (`70a06a2`) via `PR #166` (`2587a1e`): `8` roads, `97 sq mi`, `27.3 mi` span, `1.02x` SV, `202`-vertex ring, `53` markers (`marker_parity.py` PASS) |
| `2026-12-24` | **Hero Agents rename & `brand@v5.10.0` crest pin (Decision 147)** | Pinned `README.md` crest to `Colorado-Startups/brand@v5.10.0` and documented Hero Agents powered by AI with human review. Coding-agent governance stays untouched. Redeployed `photonmountain.co` from `Colorado-Startups/website` `@cs/region`. |
| `2026-12-11` | **Board `#7`, Issues & `cs-regions.json` parity** | Consolidated Board `#7` into `12` visual cards (`0` bugs). Synced root docs (`PR #155`, `fe2c5ca`) and all `6` regions (`Aero Plateau` `98 sq mi`). |
| `2026-12-11` | **Docs consolidation & `cs-regions.json` sync (`#149`)** | Deleted spent GitHub setup and system plans, synced `data/cs-regions.json`, and updated docs visually (`PR #149`, `9282912`, closes `#147`) |
| `2026-12-11` | **Boundary loop -> North Broadway & W Colfax (`#148`)** | Synced `website#255` (`a1bd813`): `9` roads, `92 sq mi`, `27.3 mi` span, `0.97x` SV, `212`-vertex ring, `53` markers (`PR #148`, `a26e8ea`, closes `#151`) |
| `2026-12-10` | **Apex launch, sync & map figures (`#137`..`#146`)** | Shipped `photonmountain.co`, `11`-tool `/mcp`, `7`-app `/ai/`, `sync-cs-data.yml`, enabled Wiki, synced `/map/` stats (`#144`/`#146`, credit `Beehtrix`), fixed `MapPoster` attribution (`#143`) |
| `2026-11-16` | **Roster delta & legal flags** | Delta-verified `19` rows in `02_substance/colorado_photonics_companies.md` and settled ASD (`excluded`) + Lever Photonics (`watchlist`) via CO SoS |
| `2026-11-12` | **Public launch (`PT-9`) & `CC0 1.0` relicense** | Opened public repo (`#19`), rulesets, `DCO`, and Bastion CI (`#39`, `#53`); licensed owned content `CC0 1.0` / `0BSD` (`LICENSING.md`) |
| `2026-10-08` | **Pre-commit tests, roster audit & `PT-7` skip** | Added `.githooks/pre-commit --self-test` (`7` fixtures), audited all `58` roster rows (`02_substance/`), documented Cowork account-skill behavior (`PT-7` skip) |
| `2026-09-22` | **Felt map, vision infographic, `PT-6`, `PT-8` base** | Published `53` markers on Felt (`Rev 7x`), built `photon_mountain_vision_build.py`, extracted `7` brand fonts + `brand_tokens.py` (`--self-test`), migrated `.claude/skills/`, created repo |
| `2026-07-06` | **Substance reframed (`PT-5`) & `Rev 7w` fact gate** | Rewrote Colorado AI seeds into corridor substance (`02_substance/`), fact-checked map notes (`Rev 7l-7w`) across `53` dots |
| `2026-07-05` | **Foundations (`PT-1`..`PT-4`), map, spin-out** | Locked `01_doctrine/brand_identity.md` (`"Build with light."`, Summit Sun), `voice.md`, `03_deliverables/maps/MAP_NOTES.md`, project system (`PT-2`), and Colorado AI separation (`TRANSFER_PLAN.md`) |

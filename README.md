<img src="https://raw.githubusercontent.com/Colorado-Startups/brand/v6.1.0/dist/crests/photon-mountain-512.png" alt="Photon Mountain crest: a dragon" width="88">

# Photon Mountain

**Build with light.**

A [Colorado Startups](https://coloradostartups.org) project, built jointly with Colorado Compute. Brand guide: [Colorado Startups brand](https://colorado-startups.github.io/brand/).

[![Map of Photon Mountain: eight-road loop around Boulder, Golden, Arvada and Denver covering 97 sq mi](https://coloradostartups.org/maps/photon-mountain.svg)](https://photonmountain.co/map/)

Photon Mountain is Colorado's Front Range corridor for computing with light: photonic chips, sensors, solar, and laser fusion across **Boulder, Golden, Arvada, and Denver**. Silicon Valley was named for the material of the last computing era. Photon Mountain is named for the medium of the next one.

## Live surface and KPIs

| Surface | Live state | Source |
| --- | --- | --- |
| Workspace explorer & data | [`photonmountain.co`](https://photonmountain.co) via `@cs/region` | [`Colorado-Startups/website`](https://github.com/Colorado-Startups/website/tree/main/sites/photon-mountain) |
| Corridor boundary | `97 sq mi` (`27.3 mi` span, `1.02x` Silicon Valley), `8` US Census TIGERweb roads | [`03_deliverables/maps/`](03_deliverables/maps/README.md) · [`coloradostartups.org/data/regions.json`](https://coloradostartups.org/data/regions.json) |
| Corridor atlas & roster | `53` mapped sites across `7` categories; `48` corridor companies (`71` statewide) and `8` corridor research anchors in substance docs | [`03_deliverables/maps/`](03_deliverables/maps/README.md) · [`02_substance/`](02_substance/README.md) |
| Region Games tally | `#1` of `7` regions (`85` startups, `55` investors, `32` events, `249` resources) | [`coloradostartups.org/regions/photon-mountain/`](https://coloradostartups.org/regions/photon-mountain/) |
| MCP & AI discovery | [`photonmountain.co/mcp`](https://photonmountain.co/mcp) (`11` tools), `llms.txt`, JSON feeds | [`Colorado-Startups/website`](https://github.com/Colorado-Startups/website/tree/main/sites/photon-mountain) |
| Brand & Hero Agents | Pinned to [`Colorado-Startups/brand@v6.1.0`](https://github.com/Colorado-Startups/brand/releases/tag/v6.1.0) via [`brand.lock.json`](brand.lock.json) (Decisions 68, 69, 72, 76, 105, 147, 149, and 151 to 154; [`61797e5`](https://github.com/Colorado-Startups/brand/commit/61797e565d68f7ef5d9a32f456411a9963139d07), Decisions 155 and 156; docs head [`f52e518`](https://github.com/Colorado-Startups/brand/commit/f52e51812b95cf82a4bac42d84e92ac3d1a900e5)). Light-only Prism palette with Navy `#001970` floor, white dragon crest, and Aspen Gold `#FFD100`. Colorado Startups keepers and Colympus teammates on `photonmountain.co` are Hero Agents powered by AI and run by Colorado Startups, with human review. | [Brand guide](https://colorado-startups.github.io/brand/) |
| Documentation & boards | [GitHub Wiki](https://github.com/Colorado-Startups/photon-mountain/wiki) · [Project Board #7](https://github.com/orgs/Colorado-Startups/projects/7) · [Quality Scorecard](https://colorado-startups.github.io/photon-mountain/) | [`quality/`](quality/) |

```mermaid
flowchart LR
  CS["coloradostartups.org/data/regions.json<br/>US Census 8-road loop (97 sq mi)"] --> HUB["Colorado-Startups/website<br/>@cs/region + sites/photon-mountain/"]
  SUB["02_substance/<br/>Sourced corridor claims + anchors"] --> HUB
  MAPS["03_deliverables/maps/<br/>53 OSM markers (ODbL)"] --> PAGES["GitHub Pages<br/>/map/ + /quality/"]
  MAPS --> INF["03_deliverables/infographics/<br/>PDF, HTML, comparison maps"]
  HUB --> LIVE["photonmountain.co + /mcp Worker"]
```

## Folder map

| Folder | Holds |
| --- | --- |
| [`00_project_system/`](00_project_system/tasks.md) | Active queue (`tasks.md`), task lifecycle, operating conventions, weekly triage |
| [`01_doctrine/`](01_doctrine/brand_identity.md) | Locked brand identity, voice rules, guidelines, `7` static brand fonts |
| [`02_substance/`](02_substance/README.md) | Anchor institutions, verified company roster, and corridor documents with dated sources |
| [`03_deliverables/`](03_deliverables/) | Corridor MapLibre atlas, GeoJSON/KML, infographics |
| [`04_tools/`](04_tools/) | Standard-library checks (`voice_lint.py`, `brand_tokens.py`, `marker_parity.py`) |
| [`quality/`](quality/) | Quality, Speed, Consumption, and Process configs ([`colorado-startups.github.io/photon-mountain/`](https://colorado-startups.github.io/photon-mountain/)) |
| [`wiki/`](wiki/Home.md) | Source Markdown for the [GitHub Wiki](https://github.com/Colorado-Startups/photon-mountain/wiki), mirrored on merge to `main` by `.github/workflows/wiki.yml` |
| [`.claude/`](.claude/), [`.githooks/`](.githooks/), [`.github/`](.github/) | Shared voice/security hooks, skills, DCO workflows, CI checks |
| [`LICENSES/`](LICENSES/) | Full license texts listed in [`LICENSING.md`](LICENSING.md) |

## Quick links and contribution

- **Community joint project (Photonic Computer):** build the open-source photonic computer across Personal, Stack, and Rack in [`Colorado-Startups/photonic-computer`](https://github.com/Colorado-Startups/photonic-computer) ([interactive 3D explorer](https://colorado-startups.github.io/photonic-computer/), [Project Board #65](https://github.com/orgs/Colorado-Startups/projects/65)).
- **Wiki and roadmap:** start at the [Photon Mountain Wiki](https://github.com/Colorado-Startups/photon-mountain/wiki) and [Project Board #7](https://github.com/orgs/Colorado-Startups/projects/7).
- **Live map:** explore [`photonmountain.co/map/`](https://photonmountain.co/map/) (Webseidon 3D) or [`03_deliverables/maps/index.html`](03_deliverables/maps/index.html) (GitHub Pages `/map/`).
- **Fact corrections and PRs:** read [`CONTRIBUTING.md`](CONTRIBUTING.md), enable hooks with `git config core.hooksPath .githooks`, sign commits with `git commit -s` for DCO, or file a [fact correction](https://github.com/Colorado-Startups/photon-mountain/issues/new?template=1-fact-correction.yml).
- **Safety and conduct:** follow [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md) and report security findings per [`SECURITY.md`](SECURITY.md).

## License

| Scope | License | Terms |
| --- | --- | --- |
| Original prose, data, brand, art | [CC0 1.0](LICENSE) | Public domain, no credit required |
| Source code | `CC0-1.0 OR 0BSD` ([0BSD](LICENSES/0BSD.txt)) | Public domain or OSI `0BSD`, your choice |
| Corridor map coordinates | [ODbL 1.0](LICENSES/ODbL-1.0.txt) | Derived from OpenStreetMap; credit "© OpenStreetMap contributors" |
| Fonts, vendored lint, Covenant | OFL 1.1, Apache 2.0, CC BY-SA 4.0 | Listed with every exception in [`LICENSING.md`](LICENSING.md) |

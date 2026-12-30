# Photon Mountain · Project Instructions
*Router file. Created 2026-06-22, spun out of the Colorado AI project. New here? Read this top-to-bottom, then `project_context.md`, then the file you need.*

## What this is

**Photon Mountain** is the identity for Colorado's computing-with-light corridor: the Front Range stretch where the state builds the future of computing on the photon, the particle of light. It is a place and ecosystem brand, the deliberate answer to "Silicon Valley." Silicon Valley was named for the material of the last computing era. Photon Mountain is named for the medium of the next one.

This project was spun out of **Colorado AI** on 2026-06-22. The split is clean:
- **Colorado AI** stays the statewide AI policy movement. It keeps its own Lead-pillar substance (photonic chips, renewable and fusion energy, and quantum for materials breakthroughs) for its candidate framework.
- **Photon Mountain** is this project: a place brand for the corridor, focused on photonics, growing its own identity, materials, and (eventually) its own movement.

The two share subject matter but are separate projects with separate brands and repos. Photon Mountain does not carry Colorado AI's motto, pillars, logo, or palette.

## Scope

**Geography.** The core corridor is **Boulder, Golden, Arvada, Denver**, with a greater ring (Louisville, Lafayette, Broomfield, Westminster, Longmont). Boulder is the research anchor (NIST, JILA, CU); Arvada holds the corridor's photonic-integrated-circuit fab; Denver is the metro anchor.

**Subject focus: what the corridor builds with light, energy, and compute.** (Broadened from light-only per Paul, 2026-07-05.)
- **Photonic chips** (processors and optical interconnects)
- **Photonic sensors and fiber optics**
- **Solar** (light as energy)
- **Laser fusion energy**
- **Energy for compute**: generation, storage, and grid research that powers the computing corridor; wind counts when it powers compute.
- **Space** when it involves solar or compute.
- **Photonic quantum only**: quantum optics and the photonic-IC fab count, because they are light-based. The broad "quantum for materials discovery" story belongs to Colorado AI, not here.

## Folder map

```
CLAUDE.md            This router
AGENTS.md            Operating manual for AI agents and automated contributors
CONTRIBUTING.md      Setup, the gates, branches, labels, licensing
SECURITY.md          Reporting, what is in place, known gaps
LICENSE              CC0 1.0 (everything Colorado Startups owns)
LICENSES/            CC0 1.0, 0BSD, ODbL 1.0 and Apache 2.0 full texts, and Git Crafter's NOTICE
LICENSING.md         CC0 1.0 (code: CC0 1.0 OR 0BSD), and the exceptions
CODE_OF_CONDUCT.md   Contributor Covenant 3.0, adapted (CC BY-SA 4.0)
README.md            What the project is
project_context.md   Five-minute overview
TRANSFER_PLAN.md     The spin-out plan and the full reference audit (founding record)
cowork_project_instructions.md  Mirror of the Cowork Settings > Instructions field
00_project_system/   The project system
tasks.md, task_protocol.md, operating_notes.md, instructions_guide.md, process/weekly-triage.md
brand.lock.json      Pinned Colorado-Startups/brand release (v6.1.0) and SHA-256 hashes
01_doctrine/
  brand_identity.md  Brand v5 canonical identity (dragon crest, light-only Prism palette)
  brand_assets/
    brand/           Pinned Brand v5 tokens.json, dragon crest, navy seal, favicon
    fonts/           The seven brand TTFs, OFL licenses, and how they were cut
    concept_d_summit_sun.svg, summit_sun_mark_onecolor.svg (retired v1 history)
  brand_guidelines.md  Usage-facing Brand v5 guidelines
  branding_best_practices.md  Place-branding practice guide, sourced, with two case studies
  voice.md           Writing conventions; tone locked 2026-07-05
  why_and_how_guide.md   Structure standard for the substance docs (rewritten native 2026-09-22)
02_substance/        Corridor substance, reframed from the Colorado AI seeds 2026-07-06 (PT-5)
  README.md          Folder guide: verification dates, usage rules, standing boundaries
  corridor_facts_and_sources.md   Anchor institutions and the honesty guardrails
  colorado_photonics_companies.md   Company roster
  photonics_why_and_how.md, energy_why_and_how.md, manufacturing_strategy.md,
  ai_compute_by_function.md, rocky_flats_restoration_brainstorm.md
03_deliverables/
  infographics/      The launch infographic, the comparison maps, and the vision infographic
    BUILD.md         How to regenerate, and what to check on every build
    photon_mountain_vision_build.py  Generates the vision page; `--check` audits the result
  maps/              The definitive corridor boundary and marker atlas
    MAP_NOTES.md     Method, sources, locked conventions; read before editing the map
04_tools/            The gates, all standard library, all with --self-test
  voice_lint.py      Dashes, sentence length, hedges, AI tells, unattributed figures (vendored from Bastion; edit it there)
  brand_tokens.py    The single source of brand values in code; checks itself against brand_identity.md
  brand_tokens_selftest.py   That check, one small function per rule; brand_tokens.py --self-test loads it by path
  marker_parity.py   The corridor atlas's four files must carry the same 53 markers
  voice_exempt.txt   Files the voice gate skips, as data, with a contract test in the hook's --self-test
.claude/             Travels with the repo
  skills/            pm-voice-check, pm-fact-guardrails, pm-task-closeout, pm-design-check
  hooks/             pm-check-voice.sh (the shared gate, --self-test), pm-check-facts.sh,
                     pm-on-edit.sh (PostToolUse router), pm-guard-bypass.sh
  commands/          /pm-voice-check, /pm-end-task
  agents/            pm-voice-reviewer (the judgment half of the voice gate)
  settings.json      Permissions and the PreToolUse bypass guard
.githooks/pre-commit The local voice and secret gate (--self-test)
.github/             Workflows, the cloud-test allowlist, issue and PR templates, CODEOWNERS, dependabot
wiki/                Source Markdown (Home.md, _Sidebar.md) mirrored to the GitHub Wiki by wiki.yml
requirements.txt     Build dependencies (the doctrine tooling needs none)
local/               Gitignored operational files
```

## Status (updated 2026-12-27)

| Surface | State | Notes |
| --- | --- | --- |
| **Website & MCP** | Live at [`photonmountain.co`](https://photonmountain.co) | Built and deployed from `Colorado-Startups/website` (`region/`); legacy `site/` and `sync-cs-data.yml` retired in `#160` |
| **Corridor loop & map** | `8` roads, `97 sq mi`, `27.3 mi` span, `1.02x` Silicon Valley | Synced (`70a06a2` / `website#601`, `#166` `2587a1e`), `53` markers. Live maps: `photonmountain.co/map/` and `/map/` on Pages |
| **Brand & deliverables** | Brand v5 Prism (`brand.lock.json` `v6.1.0`); `"Build with light."` | White dragon crest, light-only `#001970` / `#FFD100` Prism palette, `7` fonts, `tokens.json`-backed `brand_tokens.py`, vision build (`18.0`/`24.1` mi SV geometry, `BUILD.md`) |
| **Substance & roster** | Verified (`02_substance/`) | Re-searched `2026-12-27` (`48` corridor companies, `71` statewide, `8` corridor anchors); re-run `pm-fact-guardrails` before external use |
| **GitHub, board & licensing** | Public `Colorado-Startups/photon-mountain`, Wiki & [Project #7](https://github.com/orgs/Colorado-Startups/projects/7) | `CC0 1.0` content, `0BSD` code, `ODbL 1.0` points; enable `.githooks` per clone (`git config core.hooksPath .githooks`) |
| **Tooling & Cowork note** | `.claude/skills/`, hooks, pre-commit, CI & weekly triage live | Cowork reads account skills (`#60205` not planned), while `CLAUDE.md` reaches all surfaces; see `tasks.md` |
| **Colorado AI separation** | Clean (`TRANSFER_PLAN.md`) | Separate repos and brands; zero Colorado AI motto, pillars, or palette |

## Which gates fire and which wait

**Compute:** cloud first, the Mac last and small (Paul, 2026-11-02). CI, test suites, builds, browsers, e2e, renders and GPU jobs run in the cloud (`.github/workflows/cloud-test.yml` here). The MacBook Air runs only rare, seconds-long checks, such as one test file or one lint. House rule: `~/.claude/rules/compute.md` (canonical: Bastion `rules/compute.md`), which wins any disagreement.

`.claude/settings.json` is the authority on the harness wiring, and each workflow's `on:` block on the CI wiring.

| Gate | When | Blocking |
| --- | --- | --- |
| `.githooks/pre-commit` | **Fires** on every commit, once the clone has run `git config core.hooksPath .githooks`. Runs the voice gate on staged files, a gitleaks scan when gitleaks is installed, and the gate self-tests when a commit stages a gate file | Yes, on a voice FAIL or a failing self-test. The secret scan and voice warnings are advisory |
| Claude Code harness: `.claude/hooks/pm-on-edit.sh` (PostToolUse) and `.claude/hooks/pm-guard-bypass.sh` (PreToolUse on Bash) | **Fire** on every Write and Edit, and on every Bash call | The voice check: no, advisory, since the edit is already saved. The bypass guard: yes, it refuses the pre-commit bypass flag to Claude |
| GitHub Actions `ci` (Bastion's `ci-standard.yml` at v7.2.0), `voice-check`, `secret-scan` | **Fire** on pull requests and on pushes to `main`. The short job of `ci` runs the six gate self-tests and the marker parity check on every change. Its standard job runs the comparison-map geometry check when the infographics change. `secret-scan` also runs weekly | Required on every pull request: `ci / ci-ok`, `voice-check`, `secret scan` and the DCO app's `DCO`. `ci-ok` fails on a failed job or a workflow that breaks the CI standard. `voice-check` fails only on a voice FAIL |
| GitHub Actions `cloud-test` (`.github/workflows/cloud-test.yml`, a caller of the shared workflow in Colorado-Startups/.github) | **Waits** for a dispatch: `gh workflow run cloud-test.yml --ref <branch> -f script=<name>` runs a name from `.github/cloud-test.json` on a hosted runner. **Fires** on a pull request that changes the caller or the allowlist | No, advisory |
| GitHub Actions `wiki` (`.github/workflows/wiki.yml`) | **Fires** on pushes to `main` touching `wiki/**` or `.github/workflows/wiki.yml`, plus `workflow_dispatch` | No, post-merge mirror to the GitHub Wiki |

## Plugins and connectors

| Topic | Rule |
| --- | --- |
| Plugins, skills, connectors, agents, tools | All stay on in the Claude desktop app for every Cowork and Code session. A session ignores what it does not need by not loading it; sub-sessions get the full suite too. Never turn one off app-wide or in this repo's settings ([Tekton: All on, app-wide](https://github.com/SoulCraft-Org/tekton/blob/main/templates/claude/README.md#all-on-app-wide)) |

## Voice

Plain and direct, one idea per sentence. No em dashes, ever (use commas, semicolons, periods, or parentheses). Honest framing: name what is operating today versus what opens in 2026 versus what is on the horizon. Attribute every figure to a credible source or label it a goal; do not invent figures, and search before stating any current status. Full conventions in `01_doctrine/voice.md`. The tone layer locked with the identity on 2026-07-05: inspire by showing, speak to the builder, warm-technical, horizon statements labeled. The full version, with the lexicon and boilerplate, is in `01_doctrine/brand_identity.md`.

## Hard rules

- Do not invent figures, institutions, or quotes. The corridor's credibility is its honesty. Search and attribute.
- Keep the honesty guardrails on the corridor facts. An operating fab is not the same as one opening in 2026. NLR is "formerly NREL" on first reference. The Colorado Photonics Industry Association figures are the association's figures. Photonic compute is emerging, not shipping at scale.
- Free tools only unless decided otherwise.

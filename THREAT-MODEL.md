# Threat model

| Read | Covers |
|---|---|
| `2026-12-27` | Every row here, against `main`, alongside [SECURITY.md](SECURITY.md) |
| Each pull request | Adds a row for any new Worker route, workflow, write scope, or hook |

```mermaid
flowchart LR
  C["Contributor / Session"] -->|commit| H[".githooks/ Pre-commit"]
  C -->|edit| K[".claude/hooks/"]
  C -->|pull request| W[".github/workflows/"] --> R["main Repo"]
  W --> P["pages.yml"] -->|main only| Z["Quality & GitHub Pages"]
  W --> WK["wiki.yml"] -->|main only| WIKI["GitHub Wiki Mirror"]
  R --> WEB["Colorado-Startups/website<br/>Builds photonmountain.co"]
```

| Element | Threat | STRIDE | Control | Gap |
|---|---|---|---|---|
| [Workflows](.github/workflows/) | PR code accesses secrets or repo writes | Elevation | Workflows default to `contents: read`; fork runs wait for maintainer approval | None known |
| [Workflows](.github/workflows/) | Action tag mutates upstream | Tampering | Full-SHA pins required by repo settings; Dependabot monitors bumps | None known |
| [secret-scan.yml](.github/workflows/secret-scan.yml) | Secret committed to repo | Disclosure | `gitleaks` on PR, push, and weekly schedule; GitHub push protection enabled | Local hook needs `gitleaks` installed |
| [pages.yml](.github/workflows/pages.yml) | Pages deploy token misused | Elevation | `pages: write` / `id-token: write` scoped strictly to deploy job on `main` | None known |
| [wiki.yml](.github/workflows/wiki.yml) | Wiki push token misused or wiki emptied | Elevation | `contents: write` scoped strictly to `wiki` job on `main`; `WIKI_TOKEN` via env `credential.helper`; refuses if `wiki/Home.md` missing | None known |
| [04_tools/](04_tools/) | PR weakens a gate and passes | Tampering | Maintainers explicitly review changes to tools, hooks, or workflows | CI runs the PR copy |
| [.githooks/](.githooks/), [.claude/hooks/](.claude/hooks/) | Local gate bypassed | Repudiation | Required CI checks rerun every gate server-side; `.claude/hooks/` blocks `--no-verify` | Humans can bypass locally |
| [03_deliverables/maps/](03_deliverables/maps/) | Map points or boundary altered silently | Tampering | `ci / ci-ok` runs `marker_parity.py` (`53` points); boundary changes log in `MAP_NOTES.md` | Visual check verifies boundary fidelity |
| Substance docs | Unverified claim ships | Spoofing | `voice_lint.py` flags bare figures; dated sources + fact correction template required | Humans verify external sources |
| `main` | Unreviewed change lands | Elevation | Org and repo rulesets: PR required, `4` required checks, no force push | Single human maintainer |

Report security findings privately per [SECURITY.md](SECURITY.md).

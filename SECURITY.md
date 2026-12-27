# Security

## What is here

This repository holds doctrine, corridor research, deliverables, and tools for the Photon Mountain corridor. The live [`photonmountain.co`](https://photonmountain.co) Astro `7` static site, Worker, and `/mcp` server are built and served from [`Colorado-Startups/website`](https://github.com/Colorado-Startups/website) (`@cs/region`).

There is no database, user authentication, personal data, or stored secrets in this repository. The main attack surface is supply chain integrity and accidental secret disclosure.

```mermaid
flowchart LR
  DEV["Commit + Local Hooks<br/>.githooks/ & .claude/hooks/"] --> CI["Required PR Checks<br/>ci-ok · voice-check · secret scan · DCO"]
  CI --> HUB["Colorado-Startups/website<br/>Builds photonmountain.co (@cs/region)"]
```

## Reporting a vulnerability

Use [GitHub private vulnerability reporting](https://github.com/Colorado-Startups/photon-mountain/security/advisories/new) first so only maintainers see the report, or email **paul@coloradostartups.org**. Never open a public issue for a suspected secret leak.

If you find a committed secret, notify us directly without pasting the value. We treat any exposed credential as compromised and rotate it immediately. A first reply within seven days is our goal (no bug bounty).

## Controls in place

| Control | Scope | Implementation |
| --- | --- | --- |
| **Secret scanning** | Secret detection across git history and commits | GitHub push protection + `gitleaks` in [`.github/workflows/secret-scan.yml`](.github/workflows/secret-scan.yml) and local `.githooks/` |
| **Branch & PR gates** | Required checks on `main` (no direct or force push) | `ci / ci-ok`, `voice-check`, `secret scan`, and `DCO` via [`.github/workflows/`](.github/workflows/) |
| **Supply chain** | Full-SHA action pins and dependency alerts | GitHub settings require full commit SHAs; Dependabot alerts and security updates enabled |
| **Workflow tokens** | Least-privilege workflow permissions | Workflows default to `contents: read`; `pages.yml` writes GitHub Pages and `wiki.yml` mirrors `wiki/` to the GitHub Wiki from `main` |
| **Live website & `/mcp`** | Hosted in `Colorado-Startups/website` | Rate-limited Cloudflare Worker and origin/host checks live in `Colorado-Startups/website` |
| **Local hooks & tools** | Stdlib-only gate scripts and bypass prevention | `04_tools/`, `.githooks/`, and [`.claude/hooks/`](.claude/hooks/) block `--no-verify` for automated sessions |
| **Outside forks & secrets** | Fork workflow isolation and local privacy | Outside PR runs wait for maintainer approval with no secrets; `local/` stays gitignored |

## Known gaps

- **Single human maintainer:** GitHub does not let a PR author approve their own pull request, so automated checks and pinned-SHA review serve as the merge gate. Outside contributors cannot merge.
- **PR-scoped gate execution:** A pull request touching `.github/`, `.claude/hooks/`, `.githooks/`, or `04_tools/` runs its own copy of those scripts and receives explicit maintainer review before merge.
- **Client hooks are bypassable by humans:** People may pass `--no-verify` locally, while server rulesets enforce the same checks on pull requests.

## Note on the brand

Owned content and code are licensed under `CC0 1.0` / `0BSD` (`LICENSING.md`). Misusing the name or making false claims is a fact correction issue rather than a security vulnerability.

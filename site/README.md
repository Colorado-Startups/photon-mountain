# site

The live [`photonmountain.co`](https://photonmountain.co) application: an Astro `7` static build paired with a Cloudflare Worker (`site/src/worker.ts`) serving `/mcp` (`11` tools) and AI discovery endpoints. Architecture record: [`MASTER_PLAN.md`](../MASTER_PLAN.md) (Phase F).

```mermaid
flowchart LR
  CS["data/cs-regions.json<br/>coloradostartups.org sync"] --> ASTRO["astro build"]
  T["04_tools/brand_tokens.py<br/>--emit src/styles/tokens"] --> ASTRO
  D["02_substance/ + 03_deliverables/maps/<br/>92 sq mi · 9 roads · 53 markers"] --> ASTRO
  ASTRO --> DIST["dist/ Static Assets"] --> CF["Cloudflare Worker<br/>photonmountain.co + /mcp (11 tools)"]
```

## Directory map

| Path | Holds |
| --- | --- |
| `src/styles/tokens/` | `tokens.css` and `tokens.json`, emitted by `python3 04_tools/brand_tokens.py --emit site/src/styles/tokens` (CI fails on drift) |
| `src/styles/global.css` | Base typography and layout tokens |
| `src/data/` | Typed corridor facts, roster, and synced `data/cs-regions.json` adapter (`regions.ts`) |
| `src/layouts/` & `src/components/` | Page shell, `MapPoster.astro` (`212`-vertex SVG map), interactive map loader, footer, and AI sections |
| `src/pages/` | Static routes (`/`, `/map/`, `/explore/`, `/ai/`, `/world/`, `/data/`, `/llms.txt`, `/llms-full.txt`, `[slug].md.ts`, `404.astro`) |
| `src/mcp/` & `src/worker.ts` | Cloudflare Worker edge rate limiter (`60 req/60s` via `MCP_LIMIT`) and `11`-tool `/mcp` endpoint |
| `public/_headers`, `public/robots.txt`, `public/favicon.svg` | Security headers, crawler directives, and Summit Sun mark (copied from `01_doctrine/brand_assets/`; CI checks byte identity) |
| `wrangler.jsonc` | Cloudflare Workers Static Assets deployment config |

## Commands (run from repo root)

| Command | Does |
| --- | --- |
| `npm run dev` | Local preview on `localhost:3304` |
| `npm run check` | Astro and TypeScript type-check |
| `npm test` | Vitest unit suite (`corridor`, `parse`, `explore`, `home`, `light`, `mapdata`, `mapfacts`, `versus`, `art`, `content`, `mcp/*`, `worker`) |
| `npm run build` | Builds static assets into `site/dist/` (runs in CI with Playwright + axe + franchise gate) |

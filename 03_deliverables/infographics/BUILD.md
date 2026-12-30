# Building the infographics

Replaces `RESKIN_NEEDED.md`, which was retired 2026-09-22 when the re-skin landed. Everything here renders in the locked Photon Mountain identity; nothing in this folder carries Colorado AI's palette, fonts, motto, or pillar framing any more.

## What builds what

| Script | Writes | Needs |
|---|---|---|
| `photon_mountain_build.py` | `photon_mountain.pdf` | reportlab |
| `photon_mountain_map_generator.py` | both `..._vs_silicon_valley*.html` and their `_preview.png` | matplotlib |
| `photon_mountain_map_verify.py` | nothing; exits 0 only if the geometry is sound | matplotlib, via the generator it imports |
| `photon_mountain_vision_build.py` | `photon_mountain_vision.html` | nothing beyond the standard library |

`photon_mountain.html` is hand-authored, not generated. Edit it directly. It mirrors the PDF's content and reads its palette from CSS variables at the top of the file.

`photon_mountain_vision.html` is the light-ground vision infographic, and it is generated. Do not edit it by hand. Edit the build script and re-run.

Every graphic in it is drawn from project data, never from hand-placed coordinates. The corridor map and the unit-chart legend come from `../maps/photon_mountain_corridor.geojson`. The true-scale core comparison uses the `CITIES` table and the locked pixels-per-mile method in `photon_mountain_map_README.md`. The timeline comes from the dated milestones in `../../02_substance/`. So a roster change regenerates the page.

The page links out to the live corridor map at `https://photonmountain.co/map/` (built by `@cs/webseidon/map` in `Colorado-Startups/website`). The artifact sandbox blocks third-party frames, so the live map is a link and not an embed.

## Data vs. illustration sort (Brand Decision 73)

Brand Decision 73 in `Colorado-Startups/brand` requires images to come from FIBO 2.0, LTX-V 2.5, Meshy, or Rive. Layout, type, data charts, diagrams, and maps drawn from data stay code-built. This sort mirrors the pattern from `Colorado-Startups/space-peak#277` and `space-peak#278`.

```mermaid
%%{init: {"theme":"base","themeVariables":{"primaryColor":"#FAF3DD","primaryTextColor":"#001970","primaryBorderColor":"#001970","lineColor":"#001970","textColor":"#001970"}}}%%
flowchart LR
  SRC["photon_mountain.html &<br/>photon_mountain_build.py"] --> CODE["Code-built data,<br/>layout & UI icons (0 calls)"]
  SRC --> ILL["FIBO 2.0 illustration scenes<br/>(owner yes + credit estimate)"]
  ILL --> RIDGE["Corridor ridge strip<br/>(1 call; ~13 Comfy credits)"]
  ILL --> VIG["Optional 3 pillar vignettes<br/>(3 calls; ~39 Comfy credits)"]
```

### Launch infographic piece-by-piece (`photon_mountain.html` and `photon_mountain_build.py`)

| Piece | Source location | Kind | Plan (Brand Decision 73) | Spend gate |
| --- | --- | --- | --- | --- |
| **Header band** | `.header` / `header()` | Data, layout, and type | Stays code-built. | `0` FIBO calls |
| **Corridor explainer, tier pills, node rail & Greater list** | `.corridor`, `.tier`, `.nodes`, `.greater-cities` / `corridor()`, `tier_tag()`, `ray()` | Data and schematic diagram | Stays code-built. Optional future cleanup: simplify the `4` rayed node dots to plain circles so nothing echoes retired Summit Sun. | `0` FIBO calls |
| **Corridor mountain-ridge silhouette** | `<svg class="ridge"><polygon ...>` (lines 388 to 390) / `ridge()` (lines 137 to 143, 198) | **Illustration scene (FIBO 2.0 candidate)** | Hand-coded `9`-vertex (`4`-peak) polygon, not topographic data. Replace with a FIBO `2.0` sunlit Front Range ridgeline on light Prism ground above Navy `#001970`. Keep tier tags, rail, and labels as code text on top. | `1` FIBO `2.0` call (about `13` Comfy Cloud credits per `space-peak#278`, now `fluxon-ridge`). Zero-call option: crop pinned `brand@v6.1.0` `dist/regions/photon-mountain.jpg` or drop the ridge. Waits on Paul's yes. |
| **Three pillar cards (copy & stats)** | `.pillars` / `pillars()` | Data, layout, and type | Stays code-built. | `0` FIBO calls |
| **Three pillar glyphs** | `<svg class="glyph">` (`3`). In Python: `chip_glyph()`, `sun_glyph()`, `atom_glyph()` (`fusion_glyph()` unused). | UI icons (default) or FIBO `2.0` vignettes | Default stays code-built monochrome line icons (`brand_identity.md` section 3 permits `2` px icons). Optional upgrade: `3` FIBO `2.0` vignettes under code text. | `0` calls (default). Optional upgrade: `3` FIBO `2.0` calls (about `39` Comfy Cloud credits per `space-peak#278`). Waits on Paul's yes. |
| **Silicon Valley vs. Photon Mountain table** | `.compare` / `comparison()` | Data table | Stays code-built. | `0` FIBO calls |
| **Footer** | `.footer` / `footer()` | Layout, type, and pinned crest | Stays code-built. Uses pinned `brand@v6.1.0` dragon crest (`01_doctrine/brand_assets/brand/photon-mountain-512.png`). | `0` FIBO calls |

### Other infographics in this folder (zero omissions)

| Generator and output | Kind | Plan (Brand Decision 73) | Spend gate |
| --- | --- | --- | --- |
| `photon_mountain_vision_build.py` to `photon_mountain_vision.html` | Data (`53`-marker GeoJSON map, unit chart, `K = 13` px/mi comparison, dated timeline) | Stays code-built. | `0` FIBO calls |
| `photon_mountain_map_generator.py` to `photon_mountain_vs_silicon_valley*.html` and `_preview.png` | Data (`K = 8` px/mi buffered convex hulls and `2020` Census population dots) | Stays code-built. | `0` FIBO calls |

### Spend gate

Per Brand Decisions `37`, `73`, and `111`, no render runs without Paul's explicit yes and credit estimate. `Colorado-Startups/brand` `art/LICENSES.md` caps Bria Free at `1,950` monthly calls (`94` used in December `2026`, per `art/fibo-calls.yaml`). HF ZeroGPU (`paul-co-startups/brand-fibo`) bills `$0` within quota. On Comfy Cloud, `space-peak#278` spent `13` included credits per scene. Pick one render per asset with no A/B sheets and `$0` billed overage.

## Setup

Nothing renders on the MacBook Air (Paul, 2026-11-02). Every script here runs on a hosted runner through `.github/workflows/cloud-test.yml`, by a name in `.github/cloud-test.json`, so there is no local setup.

The first three scripts are stdlib plus one third-party library each, pinned in `requirements.txt` at the repo root. Their cloud entries install it on the runner, with Python 3.11. `photon_mountain_vision_build.py` needs nothing beyond the standard library, so its entries install nothing.

Brand colors, shadows, and fonts come from `04_tools/brand_tokens.py`, which loads the pinned `01_doctrine/brand_assets/brand/tokens.json` (`brand.lock.json`, `Colorado-Startups/brand@v6.1.0`). No script here hardcodes a hex value or a font name. Confirm the lockfile hashes, navy floor (`#001970`), and identity doc agree before a build:

```bash
python3 04_tools/brand_tokens.py --self-test
```

The seven brand TTFs live in `01_doctrine/brand_assets/fonts/`, with their provenance and the commands that cut them in the README there. If a font file is missing, `photon_mountain_build.py` prints `brand_fonts= False` and silently falls back to core PDF fonts, so check that line on every run.

## Regenerate

Dispatch the entry, then download what it wrote. The outputs come back as a run artifact, kept 7 days (cloud-test/README.md in Colorado-Startups/.github). Commit the regenerated files from the artifact. A dispatch reads the allowlist from `main`, and `--ref` picks the branch whose code it renders.

```bash
gh workflow run cloud-test.yml --ref <branch> -f script=render:infographic-png
gh workflow run cloud-test.yml --ref <branch> -f script=render:comparison-maps
gh workflow run cloud-test.yml --ref <branch> -f script=verify:comparison-maps
gh workflow run cloud-test.yml --ref <branch> -f script=render:vision
gh run list --workflow cloud-test.yml --limit 4
gh run download <id>
```

| Entry | Runs, in this folder | Returns |
|---|---|---|
| `render:infographic` | `python3 photon_mountain_build.py` | `photon_mountain.pdf` |
| `render:infographic-png` | the same, then `pdftoppm -png -r 200 -singlefile photon_mountain.pdf photon_mountain`, since the repo has no browser | `photon_mountain.pdf`, `photon_mountain.png` |
| `render:comparison-maps` | `python3 photon_mountain_map_generator.py .` | both `..._vs_silicon_valley*.html` and their `_preview.png` |
| `verify:comparison-maps` | `python3 photon_mountain_map_verify.py` | nothing; the run fails unless the geometry is sound |
| `render:vision` | `python3 photon_mountain_vision_build.py --check` | `photon_mountain_vision.html` |
| `check:vision-rebuild` | `python3 photon_mountain_vision_build.py`, then `git diff --exit-code --stat -- photon_mountain_vision.html` | nothing; the run fails if the rebuild changed the committed page |

The vision build takes no arguments. It finds the repo root from its own location, so it must stay in this folder.

## What to check on every build

Each line below is in the run's log, and the last lines of each entry's command are in its job summary.

- **`brand_fonts= True`** in the build script's output. False means it rendered in fallback fonts.
- **`OVERFLOW none`**. The page is US Letter and the layout is tight; a text change can push content past the bottom margin. A wider font pushes harder, which is how the re-skin first overflowed by 7pt.
- **`RESULT: PASS`** from the verifier, with core diameters 18.0 miles (Silicon Valley) and 24.1 miles (Photon Mountain). Those numbers are the locked ones in `photon_mountain_map_README.md`; if they move, the geometry changed and the README has to change with it.
- **Contrast.** `brand_tokens.check_pairing` raises on a pairing below WCAG AA and refuses Aspen Gold (`#FFD100`) as text. All surfaces are light grounds only (White `#FFFFFF`, Snowfield `#F2F4F8`, Gold Tint `#FAF3DD`, Bluebird Mist `#EBF5FE`), with Navy (`#001970`) as the darkest color anywhere and zero `#000` shadows.
- **`sites: 53`** in the vision build's output, with the seven category counts. A different total means the corridor atlas changed, so `04_tools/marker_parity.py` and `../maps/MAP_NOTES.md` both need a look before the page ships.
- **Aspen Gold carries no text on the vision page.** On Snowfield it measures 1.33, so gold text uses Gold Deep (`#786101`, 5.44) and fills under Navy text use Gold (`#FFD100`). Violet Bright (`#B296FF`) scores 2.41 on White and never carries text on light; violet text uses Violet Deep (`#6D47B8`, 5.88 on Snowfield).
- **A rebuild leaves `git status` clean.** The vision page is generated, so building it twice must produce the same bytes. If a rebuild shows the file as modified, the build is not reproducible and you cannot tell real drift from noise. This was broken once: four scale-bar coordinates were interpolated without a format spec, so they emitted a full float repr that varied in the last bits between runs. Every coordinate in a generated SVG needs a format spec. The `check:vision-rebuild` entry checks it: it rebuilds the page on the runner and fails if the committed file changed.
- **`check: PASS`** from `render:vision`, which runs `python3 photon_mountain_vision_build.py --check`. The comparison and timeline graphics pack their labels from measured character widths. A longer milestone label or city name can push past a viewBox edge, or collide with a neighbor. Neither raises on its own. The check also scans for a hex that traces to no token, and for an accent set as text where it cannot carry text. It found the Santa Clara and San Jose pins overlapping the first time it ran, which is the failure mode it exists for.

## What the verifier does and does not cover

`photon_mountain_map_verify.py` checks the **comparison maps** in this folder. It confirms city tier membership, that every city sits inside its own blob and every enclosing blob, that the blobs nest, and the real core diameters. It is a pure geometry check, indifferent to styling, which makes it a good re-skin regression test.

It does **not** touch the corridor atlas in `../maps/`. That one is guarded by `04_tools/marker_parity.py`.

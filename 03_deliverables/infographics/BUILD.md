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

## Setup

Nothing renders on the MacBook Air (Paul, 2026-11-02). Every script here runs on a hosted runner through `.github/workflows/cloud-test.yml`, by a name in `.github/cloud-test.json`, so there is no local setup.

The first three scripts are stdlib plus one third-party library each, pinned in `requirements.txt` at the repo root. Their cloud entries install it on the runner, with Python 3.11. `photon_mountain_vision_build.py` needs nothing beyond the standard library, so its entries install nothing.

Brand colors, shadows, and fonts come from `04_tools/brand_tokens.py`, which loads the pinned `01_doctrine/brand_assets/brand/tokens.json` (`brand.lock.json`, `Colorado-Startups/brand@v5.12.0`). No script here hardcodes a hex value or a font name. Confirm the lockfile hashes, navy floor (`#001970`), and identity doc agree before a build:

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

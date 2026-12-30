# Photon Mountain · Brand guidelines (v5)
*How to apply the Photon Mountain brand, written so a designer or partner can work without the steward in the room. Updated 2026-12-27 for Brand v5 and synced 2026-12-30 to `Colorado-Startups/brand@v6.1.0` (`ec0ea29`, Decisions 151 to 154; `61797e5`, Decisions 155 and 156; docs head `f52e518`; pinned in `brand.lock.json`). The canonical record lives in `brand_identity.md`: if the two files disagree, `brand_identity.md` wins and this file gets fixed.*

**Status: Brand v5 active.** Values and mark assets are pinned in `brand.lock.json` and read directly from `01_doctrine/brand_assets/brand/tokens.json` by `04_tools/brand_tokens.py`.

---

## 1. What Photon Mountain is

Photon Mountain is Colorado's Front Range corridor for computing with light: photonic chips, sensors, solar, and laser fusion, anchored by Boulder, Golden, Arvada, and Denver.

Silicon Valley was named for the material of the last computing era. Photon Mountain is named for the medium of the next one. The brand exists to inspire builders: the founders, researchers, and engineers who work in photons, energy, and compute. The full boilerplate set (25, 50, and 100 words) is in `brand_identity.md` section 2.

**Essence and master tagline: Build with light.**

The tagline is a two-level system. The master line, "Build with light.", goes everywhere: lockups, footers, social cards. The supporting line, "The era of intelligence, built with light.", is for heroes, openers, and long-form only. Never use both in the same small space.

## 2. Voice

Full conventions in `voice.md`; the lexicon and tone layer in `brand_identity.md`. The rules that settle most arguments:

- No em dashes, ever. Use commas, semicolons, periods, or parentheses.
- One idea per sentence. Plain and direct over clever.
- Attribute every figure to a named source, or label it a goal. Never invent.
- Frame time honestly: operating today, opening in 2026, or on the horizon, and say which.
- Inspire by showing. Name the lab, the instrument, the groundbreaking; cut the adjectives.
- Speak to the builder. Imperative mood is on-brand: build, come, measure, make.
- Never write "the Silicon Valley of X" in any form.

## 3. The name

- Write **Photon Mountain**: two words, both capitalized, never hyphenated.
- Do not abbreviate in external copy: no "PM," no "PhoMo."
- Programs are named under the master brand: "Photon Mountain [Program]." No sub-brand gets its own logo.
- Domains: `photonmountain.co` for the live site (registered 2026-11-16), plus `photonmountain.com` and `photonmountain.org`.
- Footer: **"Built jointly by Colorado Startups and Colorado Compute."** Colorado Startups first, set in Inter Regular in Granite (`#384C8F`) on light grounds. Type only; never merge their marks, and never call them a coalition (Brand Decision 76).

## 4. The mark: White Dragon Crest (Brand v5, Decisions 72 and 105)

The mark is the **white dragon crest**: a white dragon on a single Aspen Gold (`#FFD100`) field with gold rays and a thick Navy (`#001970`) outline. It replaces the retired v1 Summit Sun mark (kept in `brand_assets/` as history only).

Pinned files in `01_doctrine/brand_assets/brand/` (verified against `brand.lock.json`):

- Full-color crest: `photon-mountain-512.png`
- Flat one-color navy seal (for small sizes and monochrome use): `photon-mountain-seal-512.png`
- Favicon: `favicon.ico`

Placement rules:

- Sit the crest on light grounds only (`#FFFFFF`, `#F2F4F8`, `#FAF3DD`, `#EBF5FE`). There is no reversed dark-ground lockup in Brand v5.
- Clear space: generous margin around the crest. Minimum size: 24 px for the full-color crest; use the flat navy seal where detail gets tight.

Never: use the retired Summit Sun on new work, add black drop shadows, stretch or tilt the crest, recolor outside the palette, or place the crest on a dark ground.

## 5. The wordmark

"Photon Mountain" in Space Grotesk Medium, both words initial-capped, single line, tracking `-0.01em`. Lockups: horizontal (crest left, wordmark right) and stacked (crest centered above). Wordmark-only is fine where the crest already appeared.

## 6. Color (Brand v5 Prism, light only)

White light is the source, and **Navy `#001970`** (State Blue) is the darkest color anywhere (Decision 68). **Light grounds only**: there is no dark theme and no dark surface (Decision 69). Shadows use navy alpha (`rgb(0 25 112 / 0.16)`), never black (`#000`).

White and **Aspen Gold** (`#FFD100`) lead Photon Mountain. **Alpenglow** and **Laser Violet** carry forward as Prism accents. **Granite** (`#384C8F`) is tinted toward navy. All hexes resolve from `01_doctrine/brand_assets/brand/tokens.json` via `04_tools/brand_tokens.py`.

| Token | Hex | Prism step | Role |
|---|---|---|---|
| Navy | `#001970` | `navy` | Darkest color floor. Body text, keylines, outlines, text on Gold. |
| Snowfield | `#F2F4F8` | `surface` | Light ground. |
| Surface Raised | `#E6E8F1` | `surface-2` | Raised light band or hover surface. |
| White | `#FFFFFF` | `light` | Paper and primary ground. |
| Granite | `#384C8F` | `text-dim` | Secondary text, captions, rules. |
| Border | `#6675A9` | `border` | Form fields and UI boundaries. |
| Rule Hairline | `#D6DAE8` | `rule` | Decorative hairline rules only. |
| Gold | `#FFD100` | `aspen-gold.glow` | Lead fill and highlight behind Navy text. Never text. |
| Gold Mark | `#9E8107` | `aspen-gold.mark` | Gold strokes, borders, map lines, and chart marks. |
| Gold Deep | `#786101` | `aspen-gold.ink` | Gold as text on light grounds. |
| Gold Tint | `#FAF3DD` | `aspen-gold.mist` | Soft gold ground tint. |
| Alpenglow | `#D26600` | `alpenglow.mark` | Accent graphics, borders, and large text on light. |
| Alpenglow Glow | `#FF9B5A` | `alpenglow.glow` | Soft warm fill behind Navy text. Never text on light. |
| Alpenglow Deep | `#9A4901` | `alpenglow.ink` | Alpenglow as text on light grounds. |
| Dawn Tint | `#FEF0E9` | `alpenglow.mist` | Soft warm ground tint. |
| Laser Violet | `#926FE3` | `columbine.mark` | Secondary accent graphics, borders, and large text on light. |
| Violet Bright | `#B296FF` | `columbine.glow` | Soft violet fill behind Navy text. Never text on light. |
| Violet Deep | `#6D47B8` | `columbine.ink` | Violet as text on light grounds. |
| Violet Tint | `#F4F1FF` | `columbine.mist` | Soft violet ground tint. |
| Link | `#0568A4` | `bluebird.ink` | Underlined links on light grounds. |
| Bluebird Mist | `#EBF5FE` | `bluebird.mist` | Light band ground (replaces former night bands). |

Pairing rules (WCAG 2.1 ratios verified in `brand_identity.md` and `04_tools/brand_tokens.py --self-test`):

- Body text is always Navy (`#001970`) on White, Snowfield, Gold Tint, Gold, Dawn Tint, or Bluebird Mist.
- Secondary text is Granite (`#384C8F`) on light grounds.
- Accent text on light uses the ink steps: Gold Deep (`#786101`), Alpenglow Deep (`#9A4901`), Violet Deep (`#6D47B8`), or Link (`#0568A4`).
- Aspen Gold (`#FFD100`) never carries text (1.46 on White); use it as a fill under Navy text (10.47) or as decoration. Meaningful gold strokes use Gold Mark (`#9E8107`).
- Violet Bright (`#B296FF`) never carries text on light (2.41 on White); use Violet Deep (`#6D47B8`) for text on light.
- The Colorado flag-gold (`#FFD100`) ban is lifted on record (Brand v5, `plan-r4.md` section 13, row 6).

Never: use dark grounds, dark mode, or `#000` shadows; use Colorado AI's turquoise or pine-green palette; or set body text in an accent color.

## 7. Typography

All families are open-source (SIL Open Font License) and on Google Fonts, so any partner can install them free. Regions keep their own typefaces (Brand Decision 11).

| Role | Family | Weights |
|---|---|---|
| Display and headlines | Space Grotesk | Medium 500, Bold 700 |
| Body and UI | Inter | Regular 400, Medium 500, SemiBold 600 |
| Data, figures, code | Space Mono | Regular 400, Bold 700 |

Scale guidance: display 40 to 64, headline 24 to 32, body 10.5 to 12 (print points) or 16 to 18 (web px), captions in Granite. On the web, use the eight rem steps, `step0` to `step7` (14, 16, 18, 24, 32, 40, 48, and 64 px), from `tokens.css`. Never substitute look-alike fonts, and never use IBM Plex, Work Sans, or JetBrains Mono (the Colorado AI set).

## 8. Imagery and iconography

- Photography: real corridor places and instruments over stock. Sunlit Front Range labs, optics benches, and ridgelines fit the light-only Brand v5 palette; keep pixels above the Navy `#001970` floor.
- No generic circuit-board art, no AI-slop cityscapes, no stock handshakes.
- Iconography: geometric line icons, 2 px stroke, rounded joins, single palette color at a time.
- Every image of a real facility must match its honest status: do not picture a rendering as a built thing without a label.

## 9. Layout

Generous margins. White, Snowfield, Gold Tint, or Bluebird Mist fields only. Rules and captions in Granite or Rule Hairline. Shadows in navy alpha (`rgb(0 25 112 / 0.16)`), never black. Data in Space Mono. Attribution line on any piece that states a figure.

## 10. Correct and incorrect

| Correct | Incorrect |
|---|---|
| "An operating photonic-chip cleanroom sits at NIST Boulder." | "The corridor's fabs are shipping photonic processors at scale." |
| "A photonic-integrated-circuit fab is planned for Arvada, targeted for 2026 (Elevate Quantum)." | "Arvada's operating fab..." |
| "NLR (formerly NREL)" on first reference. | "NREL" or bare "NLR" on first reference. |
| "The Colorado Photonics Industry Association cites roughly 250 photonics companies statewide." | "Colorado has 250 photonics companies." |
| Dragon crest on White, Snowfield, or Gold Tint with clear space. | Retired Summit Sun on a dark panel or with a `#000` shadow. |
| "Come build with light." | "Join the revolution!" |

## 11. Using the brand (usage policy, v2)

- Anyone may use the Photon Mountain name, wordmark, dragon crest, retired Summit Sun mark, and palette for any purpose, with no approval needed (Paul, 2026-11-12).
- This document is guidance, not a condition of use. Following it keeps the mark recognizable.
- The steward is Paul; brand decisions and changes are recorded in `brand_identity.md`'s changelog.

## 12. Decision record

- **Brand v5 (2026-12-27):** synced to `Colorado-Startups/brand@v5.12.0` (`brand.lock.json`, Decisions 68, 69, 72, 76, 105, 147, and 149). White dragon crest replaces Summit Sun; light-only Prism palette with Navy `#001970` floor and Aspen Gold `#FFD100` leading.
- **Tagline:** locked 2026-07-05. Master "Build with light."; supporting "The era of intelligence, built with light." Usage rule in section 1.
- **Retired mark:** Summit Sun, picked 2026-07-05 from a four-concept review (`brand_identity.md` section 0), remains in `brand_assets/` as history.

## Changelog

- 2026-12-30 · Synced `brand.lock.json` and vendored `tokens.json` to `Colorado-Startups/brand@v6.1.0` (`ec0ea29`, `61797e5`, `f52e518`) with the 7 canonical USGS-verified regions.
- 2026-12-27 · Updated to Brand v5 (`Colorado-Startups/brand@v5.12.0`): white dragon crest, light-only Prism palette, Navy `#001970` floor, Aspen Gold `#FFD100` lead fill, Granite `#384C8F`, navy-alpha shadows, flag-gold ban lifted, and Decision 76 footer line.
- 2026-11-16 · Gold joined the v1 palette (section 6), with web type steps (section 7), domain `photonmountain.co`, and the v1 two-line footer (section 3).
- 2026-11-12 · Section 11 now usage policy v2: nothing is reserved, and no approval is needed.
- 2026-07-05 · Tagline system and Summit Sun mark locked; sections 1, 4, and 12 updated to match.
- 2026-07-05 · v1 drafted (external-ready form, internal until sign-off).

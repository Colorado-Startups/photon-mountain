---
name: pm-design-check
description: Run the Photon Mountain design check on a rendered deliverable. Confirms light-only grounds, the Navy #001970 floor, zero #000 shadows, Aspen Gold lead pairings, the white dragon crest, the type stack, and the Colorado AI carryover ban. Use when the user says "design check this", "run pm-design-check on X", "is this on brand", or before any deliverable ships.
---

# pm-design-check

The visual counterpart to `pm-voice-check`. That skill gates prose; this one gates
what a deliverable looks like. Rules source: `01_doctrine/brand_guidelines.md`,
`01_doctrine/brand_identity.md`, and the pinned `brand.lock.json`
(`Colorado-Startups/brand@v5.12.0`). If this skill and those files disagree, those
files win.

This skill owns the part of the design gate that is Photon Mountain's own. It does not
recompute contrast ratios, and it does not re-derive the tokens. Those have owners
already, named under Handoffs below.

## When to use

- An infographic, page, deck, PDF, or map is about to ship or close.
- The Task Review step of `00_project_system/task_protocol.md` is being run on a
  deliverable that has a visual surface.
- A build script that emits a visual has changed.

Do not use for: prose files with no visual surface, data files, or the corridor atlas
geometry, which `04_tools/marker_parity.py` owns.

## Inputs

1. The target file path, or the build script that produces it. Ask if not given.
2. Nothing else. The rules come from the doctrine, not from the user.

## Pass 1: the ground and navy floor

A deliverable uses light grounds only (Brand Decisions 68 and 69).

- **Light grounds only.** White (`#FFFFFF`), Snowfield (`#F2F4F8`), Gold Tint
  (`#FAF3DD`), or Bluebird Mist (`#EBF5FE`). Zero dark surfaces, zero dark mode, and
  no `var(--ink)` backgrounds.
- **Navy floor.** Navy (`#001970`) is the darkest color anywhere. Text, outlines, and
  keylines never drop below Navy luminance.
- **Navy-alpha shadows.** Every shadow uses Navy alpha (for example
  `rgb(0 25 112 / 0.16)`), never `#000` or `rgba(0,0,0,...)`.
- **Every color traces.** Each hex in the file resolves from `04_tools/brand_tokens.py`
  (pinned `01_doctrine/brand_assets/brand/tokens.json`). An undocumented hex is a
  finding.

## Pass 2: the accent rules

- **Never set body text in an accent color.** Body text is Navy (`#001970`); secondary
  text is Granite (`#384C8F`).
- **Aspen Gold (`#FFD100`) leads as a fill behind Navy text (10.47:1).** It never
  carries text on light (1.46:1 on White) or on Navy. Gold text uses Gold Deep
  (`#786101`); meaningful gold strokes use Gold Mark (`#9E8107`).
- **Alpenglow and Laser Violet carry forward as Prism accents.** Accent text on light
  uses Alpenglow Deep (`#9A4901`) or Violet Deep (`#6D47B8`). Violet Bright (`#B296FF`)
  scores 2.41 on White and never carries text on light.
- **Links.** Bluebird ink (`#0568A4`), underlined at rest.

## Pass 3: the mark and the type

- **White Dragon Crest.** The pinned dragon crest (`photon-mountain-512.png`, flat
  one-color navy seal `photon-mountain-seal-512.png` for small sizes) replaces the
  retired v1 Summit Sun mark (Decision 72; Summit Sun stays in `brand_assets/` as
  history only). Place on light grounds only with clear space; no black shadows.
- **Type stack.** Space Grotesk for display, Inter for body and UI, Space Mono for data
  and figures. No look-alike substitutes.
- **Captions in Granite (`#384C8F`). Data in Space Mono.**
- **The name.** Photon Mountain, two words, both capitalized, never hyphenated and
  never abbreviated.
- **The tagline.** Never both the master line and the supporting line in the same small
  space.
- **Footer line.** "Built jointly by Colorado Startups and Colorado Compute."
  (Decision 76; type only, marks never merged).

## Pass 4: the carryover ban

Colorado AI's non-Brand-v5 identity stays prohibited here. The flag-gold (`#FFD100`)
ban is lifted on record because Aspen Gold glow leads Photon Mountain in Brand v5
(`plan-r4.md` section 13, row 6). Any of the following in a deliverable is a defect:

- Turquoise or pine green used as Colorado AI's legacy look.
- IBM Plex, Work Sans, or JetBrains Mono.
- The Colorado AI motto, the inverted-flag mark, or the three-pillar framing.

## Pass 5: honesty on the visual surface

The voice doctrine does not stop at prose. It governs what a picture asserts.

- **A figure set large still needs its hedge.** A source that says "on the order of 250"
  is not a deliverable that says "250" in display type. Setting a number big asserts a
  precision, and the attribution line underneath does not undo it.
- **Every piece that states a figure carries an attribution line.**
- **A rendering is labeled as one.** Do not picture a planned building as a built thing.
- **The three clocks survive compression.** What operates today, what opens in 2026, and
  what is on the horizon stay distinct in a caption as much as in a paragraph. Captions
  are where this gets lost, because captions are where words get cut.

## Handoffs

- **Token drift and lockfile SHA-256**: `python3 04_tools/brand_tokens.py --self-test`.
  Run it first; if the tokens no longer match `brand.lock.json` or `brand_identity.md`,
  every later finding is unreliable.
- **Contrast math and WCAG**: the `design:accessibility-review` skill, when the session
  has it. When it does not, compute the ratios directly and say that you did.
- **Prose**: `pm-voice-check`.
- **Corridor facts and current status**: `pm-fact-guardrails`.

## Report

One consolidated report:

- Findings by pass, each with the location, the rule it breaks, and a proposed fix.
- Every hex that does not trace to a token, listed.
- Verdict: **Clean** (ship) or **Fix first** (apply the listed fixes, then re-run this
  skill).

Do not auto-apply fixes. Propose them; the designer decides.

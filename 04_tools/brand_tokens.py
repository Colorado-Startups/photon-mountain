#!/usr/bin/env python3
"""brand_tokens.py: the single source of Photon Mountain's visual identity in code.

Every build script imports its colors, fonts, shadows, and type scale from here
rather than hardcoding them, so the Brand v5 Prism identity has exactly one
definition. Colors and shadows load directly from the pinned upstream release
file 01_doctrine/brand_assets/brand/tokens.json (Colorado-Startups/brand, pinned
by brand.lock.json). The canonical doctrine record is 01_doctrine/brand_identity.md.
If this module and that document disagree, fix the drift immediately.

--self-test proves brand.lock.json hashes match the vendored files, that every
color meets the navy floor (#001970) with zero black shadows, that the module
matches brand_identity.md, and that every font and mark asset resolves on disk.

Standard library only, matching 04_tools/voice_lint.py.

Usage:
  from brand_tokens import COLOR, ROLE, SHADOW, FONT, TYPE_STEP_REM, contrast_ratio
  python3 brand_tokens.py --self-test
  python3 brand_tokens.py --emit DIR   # writes DIR/tokens.json, DIR/tokens.css

Exit codes: 0 = tokens match lockfile and identity doc, 1 = drift.
"""

import argparse
import hashlib
import importlib.util
import json
import os
import re
import sys

# ---------------------------------------------------------------- paths -----
_HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(_HERE)
IDENTITY_DOC = os.path.join(ROOT, "01_doctrine", "brand_identity.md")
FONT_DIR = os.path.join(ROOT, "01_doctrine", "brand_assets", "fonts")
BRAND_LOCK = os.path.join(ROOT, "brand.lock.json")
BRAND_ASSETS_DIR = os.path.join(ROOT, "01_doctrine", "brand_assets", "brand")
BRAND_TOKENS_JSON = os.path.join(BRAND_ASSETS_DIR, "tokens.json")

LOCK_DEST = {
    "dist/tokens.json": "tokens.json",
    "dist/crests/photon-mountain-512.png": "photon-mountain-512.png",
    "dist/crests/photon-mountain-seal-512.png": "photon-mountain-seal-512.png",
    "dist/favicons/photon-mountain/favicon.ico": "favicon.ico",
}

# ----------------------------------------------------- load pinned tokens ---
with open(BRAND_TOKENS_JSON, encoding="utf-8") as _f:
    _BRAND_TOKENS = json.load(_f)

with open(BRAND_LOCK, encoding="utf-8") as _f:
    BRAND_LOCK_DATA = json.load(_f)

BRAND_TAG = BRAND_LOCK_DATA["tag"]


def _tok(*keys):
    """Resolve a hex value from the pinned Brand v5 tokens.json."""
    node = _BRAND_TOKENS
    for k in keys:
        node = node[k]
    return node["$value"]["hex"].upper()


def _hex_rgb(hex_color):
    h = hex_color.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def _format_shadow(name):
    """Format a W3C shadow token from tokens.json as CSS box-shadow."""
    val = _BRAND_TOKENS["shadow"][name]["$value"]
    col = val["color"]
    r, g, b = _hex_rgb(col["hex"])
    alpha = col.get("alpha", 1.0)
    ox = "%g%s" % (val["offsetX"]["value"], val["offsetX"]["unit"]) if val["offsetX"]["value"] else "0"
    oy = "%g%s" % (val["offsetY"]["value"], val["offsetY"]["unit"]) if val["offsetY"]["value"] else "0"
    bl = "%g%s" % (val["blur"]["value"], val["blur"]["unit"]) if val["blur"]["value"] else "0"
    prefix = "inset " if val.get("inset") else ""
    return "%s%s %s %s rgb(%d %d %d / %g)" % (prefix, ox, oy, bl, r, g, b, alpha)


# --------------------------------------------------------------- palette ----
# Brand v5 Prism (Decisions 68 and 69): light grounds only, Navy #001970 floor.
# Every hex below is read directly from the pinned tokens.json, never hand-copied.
COLOR_NAVY = _tok("spectrum", "navy")
COLOR_SNOWFIELD = _tok("color", "surface")
COLOR_SURFACE_RAISED = _tok("color", "surface-2")
COLOR_WHITE = _tok("spectrum", "light")
COLOR_GRANITE = _tok("color", "text-dim")
COLOR_BORDER = _tok("color", "border")
COLOR_RULE_HAIRLINE = _tok("color", "rule")
COLOR_GOLD = _tok("spectrum", "aspen-gold", "glow")
COLOR_GOLD_MARK = _tok("spectrum", "aspen-gold", "mark")
COLOR_GOLD_DEEP = _tok("spectrum", "aspen-gold", "ink")
COLOR_GOLD_TINT = _tok("spectrum", "aspen-gold", "mist")
COLOR_ALPENGLOW = _tok("spectrum", "alpenglow", "mark")
COLOR_ALPENGLOW_GLOW = _tok("spectrum", "alpenglow", "glow")
COLOR_ALPENGLOW_DEEP = _tok("spectrum", "alpenglow", "ink")
COLOR_DAWN_TINT = _tok("spectrum", "alpenglow", "mist")
COLOR_LASER_VIOLET = _tok("spectrum", "columbine", "mark")
COLOR_VIOLET_BRIGHT = _tok("spectrum", "columbine", "glow")
COLOR_VIOLET_DEEP = _tok("spectrum", "columbine", "ink")
COLOR_VIOLET_TINT = _tok("spectrum", "columbine", "mist")
COLOR_LINK = _tok("color", "link")
COLOR_BLUEBIRD_MIST = _tok("spectrum", "bluebird", "mist")

COLOR = {
    "navy": COLOR_NAVY,
    "snowfield": COLOR_SNOWFIELD,
    "surface_raised": COLOR_SURFACE_RAISED,
    "white": COLOR_WHITE,
    "granite": COLOR_GRANITE,
    "border": COLOR_BORDER,
    "rule_hairline": COLOR_RULE_HAIRLINE,
    "gold": COLOR_GOLD,
    "gold_mark": COLOR_GOLD_MARK,
    "gold_deep": COLOR_GOLD_DEEP,
    "gold_tint": COLOR_GOLD_TINT,
    "alpenglow": COLOR_ALPENGLOW,
    "alpenglow_glow": COLOR_ALPENGLOW_GLOW,
    "alpenglow_deep": COLOR_ALPENGLOW_DEEP,
    "dawn_tint": COLOR_DAWN_TINT,
    "laser_violet": COLOR_LASER_VIOLET,
    "violet_bright": COLOR_VIOLET_BRIGHT,
    "violet_deep": COLOR_VIOLET_DEEP,
    "violet_tint": COLOR_VIOLET_TINT,
    "link": COLOR_LINK,
    "bluebird_mist": COLOR_BLUEBIRD_MIST,
}

# Navy-alpha shadows (zero black anywhere; Decision 68 and plan-r4 section 6).
_NR, _NG, _NB = _hex_rgb(COLOR_NAVY)
SHADOW = {
    "glow": _format_shadow("glow"),
    "edge": _format_shadow("edge"),
    "card": "0 2px 12px rgb(%d %d %d / 0.16)" % (_NR, _NG, _NB),
    "text_halo": "0 0 4px rgb(%d %d %d / 0.85), 0 1px 3px rgb(%d %d %d / 0.9)" % (
        _NR, _NG, _NB, _NR, _NG, _NB),
}


def mix(a, b, t):
    """Blend two #RRGGBB colors in sRGB. t=0 returns a, t=1 returns b."""
    a, b = a.lstrip("#"), b.lstrip("#")
    out = []
    for i in (0, 2, 4):
        ca, cb = int(a[i:i + 2], 16), int(b[i:i + 2], 16)
        out.append(round(ca + (cb - ca) * t))
    return "#%02X%02X%02X" % tuple(out)


# Semantic roles, light grounds only (Decision 69).
ROLE = {
    "text_primary": COLOR_NAVY,
    "text_secondary": COLOR_GRANITE,
    "surface_paper": COLOR_WHITE,
    "surface_light": COLOR_SNOWFIELD,
    "surface_raised": COLOR_SURFACE_RAISED,
    "surface_band": COLOR_BLUEBIRD_MIST,
    "surface_tint_gold": COLOR_GOLD_TINT,
    "surface_tint": COLOR_DAWN_TINT,
    "surface_tint_violet": COLOR_VIOLET_TINT,
    "region_fill": COLOR_GOLD,
    "on_region_fill": COLOR_NAVY,
    "accent": COLOR_GOLD,
    "accent_mark": COLOR_GOLD_MARK,
    "accent_text_on_light": COLOR_GOLD_DEEP,
    "accent2": COLOR_ALPENGLOW,
    "accent2_glow": COLOR_ALPENGLOW_GLOW,
    "accent2_text_on_light": COLOR_ALPENGLOW_DEEP,
    "accent3": COLOR_LASER_VIOLET,
    "accent3_glow": COLOR_VIOLET_BRIGHT,
    "accent3_text_on_light": COLOR_VIOLET_DEEP,
    "link": COLOR_LINK,
    "border": COLOR_BORDER,
    "rule": COLOR_GRANITE,
    "rule_hairline": COLOR_RULE_HAIRLINE,
}

# Colors that must never carry body text.
ACCENT_COLORS = frozenset({
    COLOR_GOLD, COLOR_GOLD_MARK, COLOR_GOLD_DEEP,
    COLOR_ALPENGLOW, COLOR_ALPENGLOW_GLOW, COLOR_ALPENGLOW_DEEP,
    COLOR_LASER_VIOLET, COLOR_VIOLET_BRIGHT, COLOR_VIOLET_DEEP,
})

# Aspen Gold (#FFD100) carries no text at any size on any ground; gold text
# uses Gold Deep (#786101), and fills under Navy text use Gold.
GRAPHIC_ONLY = frozenset({COLOR_GOLD})

# ------------------------------------------------------------------ type ----
FONT_DISPLAY = "Space Grotesk"   # Google Fonts, OFL
FONT_BODY = "Inter"              # Google Fonts, OFL
FONT_MONO = "Space Mono"         # Google Fonts, OFL

# Role -> (family, weight, filename). Exactly the weights the Typography table
# names; see 01_doctrine/brand_assets/fonts/README.md for how they were cut.
FONT = {
    "display_medium": (FONT_DISPLAY, 500, "SpaceGrotesk-Medium.ttf"),
    "display_bold": (FONT_DISPLAY, 700, "SpaceGrotesk-Bold.ttf"),
    "body_regular": (FONT_BODY, 400, "Inter-Regular.ttf"),
    "body_medium": (FONT_BODY, 500, "Inter-Medium.ttf"),
    "body_semibold": (FONT_BODY, 600, "Inter-SemiBold.ttf"),
    "mono_regular": (FONT_MONO, 400, "SpaceMono-Regular.ttf"),
    "mono_bold": (FONT_MONO, 700, "SpaceMono-Bold.ttf"),
}

# Print points, from "Type scale for PT-6" in brand_identity.md.
TYPE_SCALE_PRINT = {
    "display_min": 40, "display_max": 64,
    "headline_min": 24, "headline_max": 32,
    "body_min": 10.5, "body_max": 12,
}
TYPE_SCALE_WEB_BODY = (16, 18)  # px

# Web type scale in rem (1rem = 16 px), matching STEPn lines in brand_identity.md.
TYPE_STEP_REM = {
    "step0": 0.875,  # caption, 14 px
    "step1": 1.0,    # body, 16 px
    "step2": 1.125,  # body, 18 px
    "step3": 1.5,    # headline, 24 px
    "step4": 2.0,    # headline, 32 px
    "step5": 2.5,    # display, 40 px
    "step6": 3.0,    # display, 48 px
    "step7": 4.0,    # display, 64 px
}
TYPE_RANGES_WEB_PX = {"caption": (14, 14), "body": TYPE_SCALE_WEB_BODY,
                      "headline": (24, 32), "display": (40, 64)}

WORDMARK_FONT = FONT["display_medium"]
WORDMARK_TRACKING_EM = -0.01

# ----------------------------------------------------------------- marks ----
MARK_DRAGON_CREST = os.path.join(BRAND_ASSETS_DIR, "photon-mountain-512.png")
MARK_DRAGON_SEAL = os.path.join(BRAND_ASSETS_DIR, "photon-mountain-seal-512.png")
MARK_FAVICON = os.path.join(BRAND_ASSETS_DIR, "favicon.ico")
MARK_SUMMIT_SUN_RETIRED = os.path.join(ROOT, "01_doctrine", "brand_assets",
                                       "concept_d_summit_sun.svg")


# ------------------------------------------------------------- functions ----
def font_path(role):
    """Absolute path to the TTF for a FONT role. Raises if the role is unknown."""
    try:
        _family, _weight, filename = FONT[role]
    except KeyError:
        raise KeyError("unknown font role %r; known roles: %s"
                       % (role, ", ".join(sorted(FONT)))) from None
    return os.path.join(FONT_DIR, filename)


def sha256_file(path):
    """Lowercase SHA-256 hex digest of a file."""
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def _srgb_to_linear(c):
    c = c / 255.0
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def relative_luminance(hex_color):
    """WCAG 2.1 relative luminance for a #RRGGBB string."""
    h = hex_color.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    return (0.2126 * _srgb_to_linear(r)
            + 0.7152 * _srgb_to_linear(g)
            + 0.0722 * _srgb_to_linear(b))


def contrast_ratio(fg, bg):
    """WCAG 2.1 contrast ratio between two #RRGGBB colors. 1.0 to 21.0."""
    a, b = relative_luminance(fg), relative_luminance(bg)
    lo, hi = sorted((a, b))
    return (hi + 0.05) / (lo + 0.05)


class ContrastError(AssertionError):
    """A color pairing that would render below WCAG AA."""


def check_pairing(fg, bg, large=False, where="", graphic=False):
    """Assert a foreground/background pairing clears WCAG AA.

    fg, bg  -- #RRGGBB strings, ideally from ROLE
    large   -- True for text at or above 18pt regular / 14pt bold
    where   -- optional caller label, quoted back in the error
    graphic -- True for a non-text mark (icon, rule, chart mark), held to
               WCAG's 3.0 non-text floor; the only use a GRAPHIC_ONLY color gets

    Returns True, or raises ContrastError.
    """
    label = "%s: " % where if where else ""
    if fg.upper() in GRAPHIC_ONLY and not graphic:
        raise ContrastError("%s%s is graphic only; gold text uses Gold Deep."
                            % (label, fg))
    threshold = 3.0 if (large or graphic) else 4.5
    ratio = contrast_ratio(fg, bg)
    if ratio < threshold:
        raise ContrastError(
            "%s%s on %s scores %.2f, below the WCAG AA floor of %.1f for %s. "
            "Pick an approved pairing from brand_identity.md, or pass "
            "large=True if this really is display type."
            % (label, fg, bg, ratio, threshold,
               "graphics" if graphic else "large text" if large else "body text"))
    return True


def emit(out_dir):
    """Write tokens.json and tokens.css into out_dir. Same tokens, same bytes."""
    tokens = {
        "brand_tag": BRAND_TAG,
        "color": dict(sorted(COLOR.items())),
        "shadow": dict(sorted(SHADOW.items())),
        "type": {k: "%grem" % v for k, v in TYPE_STEP_REM.items()},
    }
    css = [
        "/* Generated by 04_tools/brand_tokens.py --emit from brand@%s. Do not edit. */" % BRAND_TAG,
        ":root {",
        "  color-scheme: only light;",
    ]
    css += ["  --color-%s: %s;" % (k.replace("_", "-"), v)
            for k, v in tokens["color"].items()]
    css += ["  --shadow-%s: %s;" % (k.replace("_", "-"), v)
            for k, v in tokens["shadow"].items()]
    css += ["  --%s: %s;" % kv for kv in tokens["type"].items()]
    os.makedirs(out_dir, exist_ok=True)
    for name, body in (("tokens.json", json.dumps(tokens, indent=2)),
                       ("tokens.css", "\n".join(css + ["}"]))):
        with open(os.path.join(out_dir, name), "w", encoding="utf-8",
                  newline="\n") as f:
            f.write(body + "\n")
    return tokens


# ----------------------------------------------------------------- tests ----
def tokens_from_identity_doc():
    """Re-read the COLOR_* block out of brand_identity.md."""
    if not os.path.isfile(IDENTITY_DOC):
        return None, "identity doc not found at %s" % IDENTITY_DOC
    text = open(IDENTITY_DOC, encoding="utf-8").read()
    found = dict(re.findall(r"^(COLOR_[A-Z_]+)\s*=\s*\"(#[0-9A-Fa-f]{6})\"",
                            text, re.M))
    if not found:
        return None, "no COLOR_* token block found in the identity doc"
    return found, None


def self_test():
    """Run brand_tokens_selftest.py, loaded by path so it works under python3 -I."""
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "brand_tokens_selftest.py")
    spec = importlib.util.spec_from_file_location("brand_tokens_selftest", path)
    checks = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(checks)
    return checks.run(sys.modules[__name__])


def main(argv=None):
    parser = argparse.ArgumentParser(description="Photon Mountain brand tokens (v5)")
    parser.add_argument("--self-test", action="store_true",
                        help="verify brand.lock.json, navy floor, and brand_identity.md")
    parser.add_argument("--emit", metavar="DIR",
                        help="write tokens.json and tokens.css into DIR")
    args = parser.parse_args(argv)
    if args.self_test:
        return self_test()
    if args.emit:
        emit(args.emit)
        print("wrote tokens.json and tokens.css to %s" % args.emit)
        return 0
    print("brand_tag        %s" % BRAND_TAG)
    print()
    for name, value in sorted(COLOR.items()):
        print("%-16s %s" % (name, value))
    print()
    for role in sorted(FONT):
        family, weight, filename = FONT[role]
        print("%-16s %s %d  %s" % (role, family, weight, filename))
    return 0


if __name__ == "__main__":
    sys.exit(main())

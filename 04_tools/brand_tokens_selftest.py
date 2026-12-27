"""The --self-test of brand_tokens.py, one small check per rule.

brand_tokens.py loads this file by path and passes itself in as `bt`, so the
checks read the running module's tokens and the self-test works under
`python3 -I`, which keeps the script's folder off sys.path. Each check returns
(failures, ok_line): an empty failure list prints "self-test: <ok_line>: OK".
Standard library only.
"""

import json
import os
import re
import tempfile


def check_brand_lock(bt, _):
    """brand.lock.json pins Colorado-Startups/brand and every vendored file matches SHA-256."""
    fails = []
    if not os.path.isfile(bt.BRAND_LOCK):
        return ["brand.lock.json not found at %s" % bt.BRAND_LOCK], ""
    lock = json.loads(open(bt.BRAND_LOCK, encoding="utf-8").read())
    if lock.get("repo") != "Colorado-Startups/brand":
        fails.append("brand.lock.json repo=%r (expected 'Colorado-Startups/brand')" % lock.get("repo"))
    if not lock.get("tag") or not lock.get("commit"):
        fails.append("brand.lock.json must specify non-empty tag and commit")
    files = lock.get("files") or {}
    if not files:
        fails.append("brand.lock.json has no pinned files")
    for src, expected in sorted(files.items()):
        dest_name = bt.LOCK_DEST.get(src)
        if not dest_name:
            fails.append("unmapped lock entry %s" % src)
            continue
        local = os.path.join(bt.BRAND_ASSETS_DIR, dest_name)
        if not os.path.isfile(local):
            fails.append("missing vendored asset %s" % dest_name)
            continue
        actual = bt.sha256_file(local)
        if actual != expected:
            fails.append("sha256 mismatch for %s: expected %s got %s" % (dest_name, expected, actual))
    return fails, "brand.lock.json (%s): %d pinned files verified" % (lock.get("tag"), len(files))


def check_palette(bt, declared):
    """Every COLOR_* constant loaded from tokens.json matches brand_identity.md."""
    mine = {k: v for k, v in vars(bt).items()
            if k.startswith("COLOR_") and isinstance(v, str)}
    fails = []
    missing = sorted(set(declared) - set(mine))
    extra = sorted(set(mine) - set(declared))
    if missing:
        fails.append("in the identity doc but not this module: %s" % ", ".join(missing))
    if extra:
        fails.append("in this module but not the identity doc: %s" % ", ".join(extra))
    fails += ["%s doc=%s module=%s" % (k, declared[k], mine[k])
              for k in sorted(set(declared) & set(mine))
              if declared[k].upper() != mine[k].upper()]
    return fails, "%d palette tokens match the identity doc" % len(declared)


def check_navy_floor(bt, _):
    """Every token stays at or above Navy (#001970) luminance, and shadows contain no black."""
    floor = bt.relative_luminance(bt.COLOR_NAVY)
    fails = []
    for name, hex_val in sorted(bt.COLOR.items()):
        lum = bt.relative_luminance(hex_val)
        if lum < floor - 1e-6:
            fails.append("COLOR[%s]=%s luminance %.5f below navy floor %.5f" % (name, hex_val, lum, floor))
    for role, hex_val in sorted(bt.ROLE.items()):
        lum = bt.relative_luminance(hex_val)
        if lum < floor - 1e-6:
            fails.append("ROLE[%s]=%s luminance %.5f below navy floor %.5f" % (role, hex_val, lum, floor))
    bad_shadow = re.compile(r"#000(?:000)?\b|rgba?\(\s*0[\s,]+0[\s,]+0\b", re.I)
    for name, val in sorted(bt.SHADOW.items()):
        if bad_shadow.search(val):
            fails.append("SHADOW[%s] contains black: %s" % (name, val))
    return fails, "all %d colors and %d shadows respect the navy floor" % (len(bt.COLOR), len(bt.SHADOW))


def check_marks(bt, _):
    """Every active Brand v5 mark asset resolves on disk."""
    marks = {
        "dragon_crest": bt.MARK_DRAGON_CREST,
        "dragon_seal": bt.MARK_DRAGON_SEAL,
        "favicon": bt.MARK_FAVICON,
    }
    fails = ["missing mark %s (%s)" % (k, p) for k, p in sorted(marks.items()) if not os.path.isfile(p)]
    return fails, "%d Brand v5 mark assets resolve" % len(marks)


def check_fonts(bt, _):
    """Every font the type scale names must resolve."""
    absent = [f for f in map(bt.font_path, bt.FONT) if not os.path.isfile(f)]
    return (["missing font %s" % os.path.basename(f) for f in absent],
            "%d font files resolve" % len(bt.FONT))


def check_contrast(bt, _):
    """The contrast figures brand_identity.md states, re-derived here."""
    expected = [
        (bt.COLOR_NAVY, bt.COLOR_WHITE, 15.3),
        (bt.COLOR_NAVY, bt.COLOR_SNOWFIELD, 13.9),
        (bt.COLOR_NAVY, bt.COLOR_GOLD_TINT, 13.8),
        (bt.COLOR_NAVY, bt.COLOR_GOLD, 10.5),
        (bt.COLOR_GRANITE, bt.COLOR_WHITE, 8.1),
        (bt.COLOR_GRANITE, bt.COLOR_SNOWFIELD, 7.3),
        (bt.COLOR_GOLD_DEEP, bt.COLOR_WHITE, 6.0),
        (bt.COLOR_GOLD_DEEP, bt.COLOR_SNOWFIELD, 5.4),
        (bt.COLOR_GOLD_DEEP, bt.COLOR_GOLD_TINT, 5.4),
        (bt.COLOR_ALPENGLOW_DEEP, bt.COLOR_WHITE, 6.3),
        (bt.COLOR_VIOLET_DEEP, bt.COLOR_WHITE, 6.5),
        (bt.COLOR_LINK, bt.COLOR_WHITE, 6.0),
    ]
    fails = ["contrast %s on %s doc=%.1f computed=%.2f" % (f, b, e, bt.contrast_ratio(f, b))
             for f, b, e in expected if abs(bt.contrast_ratio(f, b) - e) > 0.1]
    return fails, "%d contrast ratios match the identity doc" % len(expected)


def check_hairline(bt, _):
    """The hairline rule stays visibly distinct from white without dominating."""
    ratio = bt.contrast_ratio(bt.COLOR_RULE_HAIRLINE, bt.COLOR_WHITE)
    fails = [] if 1.05 <= ratio <= 2.00 else ["hairline rule contrast %.2f outside 1.05-2.00" % ratio]
    return fails, "hairline rule reads on white (%.2f)" % ratio


def check_gate(bt, _):
    """The gate must raise on low-contrast light pairings and pass approved pairings."""
    try:
        bt.check_pairing(bt.COLOR_VIOLET_BRIGHT, bt.COLOR_WHITE, where="self-test")
        return ["contrast gate did NOT raise on violet-bright over white"], ""
    except bt.ContrastError:
        pass
    try:
        bt.check_pairing(bt.COLOR_GOLD, bt.COLOR_NAVY, where="self-test")
        return ["contrast gate did NOT refuse graphic-only gold as text on navy"], ""
    except bt.ContrastError:
        pass
    try:
        bt.check_pairing(bt.COLOR_VIOLET_DEEP, bt.COLOR_WHITE)
        bt.check_pairing(bt.COLOR_NAVY, bt.COLOR_GOLD)
        bt.check_pairing(bt.COLOR_ALPENGLOW, bt.COLOR_WHITE, large=True)
        bt.check_pairing(bt.COLOR_GOLD_MARK, bt.COLOR_WHITE, graphic=True)
    except bt.ContrastError as exc:
        return ["gate rejected a valid pairing (%s)" % exc], ""
    return [], "contrast gate raises on bad pairings and passes approved v5 pairings"


def check_body_roles(bt, _):
    """No accent color may be offered as a body-text role."""
    leaked = sorted(r for r in ("text_primary", "text_secondary")
                    if bt.ROLE[r] in bt.ACCENT_COLORS)
    fails = ["accent color used for body text role(s) %s" % ", ".join(leaked)] if leaked else []
    return fails, "no accent color in a body-text role"


def check_gold(bt, _):
    """Every approved Aspen Gold pairing passes the gate, and Gold text is refused."""
    pairs = [
        (bt.COLOR_GOLD_DEEP, bt.COLOR_SNOWFIELD, False),
        (bt.COLOR_GOLD_DEEP, bt.COLOR_WHITE, False),
        (bt.COLOR_GOLD_DEEP, bt.COLOR_GOLD_TINT, False),
        (bt.COLOR_NAVY, bt.COLOR_GOLD, False),
        (bt.COLOR_NAVY, bt.COLOR_GOLD_TINT, False),
        (bt.COLOR_GOLD_MARK, bt.COLOR_WHITE, True),
        (bt.COLOR_GOLD_MARK, bt.COLOR_SNOWFIELD, True),
    ]

    def refusal(fg, bg, graphic=False):
        try:
            bt.check_pairing(fg, bg, where="gold", graphic=graphic)
            return None
        except bt.ContrastError as exc:
            return str(exc)

    fails = [m for m in (refusal(*p) for p in pairs) if m]
    if not refusal(bt.COLOR_GOLD, bt.COLOR_NAVY):
        fails.append("the gate let Aspen Gold carry text")
    return fails, "%d gold pairings pass the gate, gold text is refused" % len(pairs)


def check_type_scale(bt, _):
    """The doc's STEPn lines match, steps ascend, and each lands inside a web range the doc names."""
    doc = open(bt.IDENTITY_DOC, encoding="utf-8").read()
    doc_steps = {k.lower(): float(v) for k, v in re.findall(r"^(STEP\d+)\s*=\s*([0-9.]+)", doc, re.M)}
    steps = list(bt.TYPE_STEP_REM.values())
    in_range = all(any(lo <= s * 16 <= hi for lo, hi in bt.TYPE_RANGES_WEB_PX.values()) for s in steps)
    good = doc_steps == bt.TYPE_STEP_REM and steps == sorted(set(steps)) and in_range
    fails = [] if good else ["type scale differs from the doc, repeats a step or leaves the doc's ranges"]
    return fails, "%d type steps match the doc and its ranges" % len(steps)


def check_emit(bt, _):
    """--emit: both files carry this module's tokens, light-only scheme, and rerun identically."""
    with tempfile.TemporaryDirectory() as tmp:
        runs = []
        for _ in range(2):
            bt.emit(tmp)
            runs.append([open(os.path.join(tmp, n), encoding="utf-8").read() for n in ("tokens.json", "tokens.css")])
    js = json.loads(runs[0][0])
    css_pairs = dict(re.findall(r"--([a-z0-9-]+): ([^;]+);", runs[0][1]))
    want_css = {"color-" + k.replace("_", "-"): v for k, v in js["color"].items()}
    want_css.update({"shadow-" + k.replace("_", "-"): v for k, v in js["shadow"].items()})
    want_css.update(js["type"])
    good = (
        set(js) == {"brand_tag", "color", "shadow", "type"}
        and js["brand_tag"] == bt.BRAND_TAG
        and runs[0] == runs[1]
        and "color-scheme: only light;" in runs[0][1]
        and css_pairs == want_css
        and js["color"] == bt.COLOR
        and js["shadow"] == bt.SHADOW
        and list(js["type"]) == list(bt.TYPE_STEP_REM)
    )
    fails = [] if good else ["--emit output drifts from the module"]
    return fails, "--emit writes %d colors, %d shadows, and %d type steps, twice the same" % (
        len(js["color"]), len(js["shadow"]), len(js["type"]))


CHECKS = [
    check_brand_lock, check_palette, check_navy_floor, check_marks, check_fonts,
    check_contrast, check_hairline, check_gate, check_body_roles, check_gold,
    check_type_scale, check_emit,
]


def run(bt):
    declared, err = bt.tokens_from_identity_doc()
    if err:
        print("self-test: %s: FAIL" % err)
        return 1
    ok = True
    for check in CHECKS:
        fails, ok_line = check(bt, declared)
        for f in fails:
            print("self-test: %s: FAIL" % f)
        if not fails:
            print("self-test: %s: OK" % ok_line)
        ok = ok and not fails
    print("self-test:", "PASS" if ok else "FAIL")
    return 0 if ok else 1

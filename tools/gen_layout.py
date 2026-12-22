#!/usr/bin/env python3
"""Writes the TBK Mini drawing for the Keymap Editor (JSON) and ZMK Studio (overlay).

Both come from this one table. Column stagger and thumb angles are the Scylla's, from
the same case family, minus one row. The right half mirrors the left."""
import json, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
STAGGER = [91, 91, 32, 0, 21, 21]                    # outer to inner column
THUMBS = [(500, 332, 0), (602, 341, 10), (716, 368, 20)]  # x, y, rotation around the key's centre
MIRROR = 1600                                        # x of the last column

keys = []                                            # row, col, x, y, rotation
for r in range(3):
    left = [(r, c, c * 100, STAGGER[c] + r * 100, 0) for c in range(6)]
    keys += left + [(r, 11 - c, MIRROR - x, y, 0) for _, c, x, y, _ in reversed(left)]
left = [(3, 3 + i, x, y, a) for i, (x, y, a) in enumerate(THUMBS)]
keys += left + [(3, 11 - c, MIRROR - x, y, -a) for _, c, x, y, a in reversed(left)]
assert len(keys) == 42

def editor(k):
    r, c, x, y, a = k
    e = {"row": r, "col": c, "x": x / 100, "y": y / 100}
    if a: e.update(r=a, rx=(x + 50) / 100, ry=(y + 50) / 100)
    return "        " + json.dumps(e)
text = ('{\n  "id": "tbk_mini",\n  "name": "TBK Mini",\n  "layouts": {\n    "LAYOUT": {\n      "name": "TBK Mini",\n'
        '      "layout": [\n' + ",\n".join(map(editor, keys)) + '\n      ]\n    }\n  },\n  "sensors": []\n}\n')
json.loads(text)
(ROOT / "config/info.json").write_text(text)

def studio(k):
    _, _, x, y, a = k
    rot, rx, ry = (f"({a})" if a < 0 else str(a), x + 50, y + 50) if a else ("0", 0, 0)
    return f"<&key_physical_attrs 100 100 {x:4} {y:3} {rot:>7} {rx:4} {ry:3}>"
rows = "\n            , ".join(map(studio, keys))
(ROOT / "boards/shields/tbk_mini/tbk_mini.overlay").write_text(f"""/*
 * TBK Mini drawing on the Corne matrix: same pins, diodes and key order as a Corne.
 * Written by tools/gen_layout.py; config/info.json is the Keymap Editor's copy.
 */

/ {{
    chosen {{
        zmk,physical-layout = &tbk_mini_layout;
    }};

    tbk_mini_layout: tbk_mini_layout {{
        compatible = "zmk,physical-layout";
        display-name = "TBK Mini";
        transform = <&default_transform>;

        keys  //                     w   h    x   y     rot   rx  ry
            = {rows}
            ;
    }};
}};

/* Remove the Corne drawings, so the TBK Mini is the only one on offer. */
/delete-node/ &layouts_foostan_corne_position_map;
/delete-node/ &foostan_corne_6col_layout;
/delete-node/ &foostan_corne_5col_layout;
""")

# picture for the README
box = []
for r, c, x, y, a in keys:
    box.append(f'<rect x="{x+4}" y="{y+4}" width="92" height="92" rx="12" fill="#fff" stroke="#333" stroke-width="4" transform="rotate({a} {x+50} {y+50})"/>')
(ROOT / "docs/layout.svg").write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="-30 -30 1760 560" width="880"><rect x="-30" y="-30" width="1760" height="560" fill="#e9e9ee"/>' + "".join(box) + "</svg>\n")

"""Builds themes/*.json from the Monokai Pro filter palettes and prints contrast ratios.

Usage: python3 scripts/generate.py
"""

import json, os

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "themes")

# Monokai Pro filter palettes (monokai-pro.nvim + iTerm2-Color-Schemes ports).
# Light Sun's dark1/dark2/dimmed2/dimmed5 are derived from the Light filter's offsets.
P = {
 "pro":       dict(dark2="#19181a", dark1="#221f22", bg="#2d2a2e", text="#fcfcfa", red="#ff6188", orange="#fc9867", yellow="#ffd866", green="#a9dc76", blue="#78dce8", purple="#ab9df2", d1="#c1c0c0", d2="#939293", d3="#727072", d4="#5b595c", d5="#403e41"),
 "classic":   dict(dark2="#161613", dark1="#1d1e19", bg="#272822", text="#fdfff1", red="#f92672", orange="#fd971f", yellow="#e6db74", green="#a6e22e", blue="#66d9ef", purple="#ae81ff", d1="#c0c1b5", d2="#919288", d3="#6e7066", d4="#57584f", d5="#3b3c35"),
 "machine":   dict(dark2="#161b1e", dark1="#1d2528", bg="#273136", text="#f2fffc", red="#ff6d7e", orange="#ffb270", yellow="#ffed72", green="#a2e57b", blue="#7cd5f1", purple="#baa0f8", d1="#b8c4c3", d2="#8b9798", d3="#6b7678", d4="#545f62", d5="#3a4449"),
 "octagon":   dict(dark2="#161821", dark1="#1e1f2b", bg="#282a3a", text="#eaf2f1", red="#ff657a", orange="#ff9b5e", yellow="#ffd76d", green="#bad761", blue="#9cd1bb", purple="#c39ac9", d1="#b2b9bd", d2="#888d94", d3="#696d77", d4="#535763", d5="#3a3d4b"),
 "ristretto": dict(dark2="#191515", dark1="#211c1c", bg="#2c2525", text="#fff1f3", red="#fd6883", orange="#f38d70", yellow="#f9cc6c", green="#adda78", blue="#85dacc", purple="#a8a9eb", d1="#c3b7b8", d2="#948a8b", d3="#72696a", d4="#5b5353", d5="#403838"),
 "spectrum":  dict(dark2="#131313", dark1="#191919", bg="#222222", text="#f7f1ff", red="#fc618d", orange="#fd9353", yellow="#fce566", green="#7bd88f", blue="#5ad4e6", purple="#948ae3", d1="#bab6c0", d2="#8b888f", d3="#69676c", d4="#525053", d5="#363537"),
 "light":     dict(dark2="#d3cdcc", dark1="#ede7e5", bg="#faf4f2", text="#29242a", red="#e14775", orange="#e16032", yellow="#cc7a0a", green="#269d69", blue="#1c8ca8", purple="#7058be", d1="#706b6e", d2="#918c8e", d3="#a59fa0", d4="#bfb9ba", d5="#d3cdcc"),
 "light-sun": dict(dark2="#d2c9c4", dark1="#ebe2da", bg="#f8efe7", text="#2c232e", red="#ce4770", orange="#d4572b", yellow="#b16803", green="#218871", blue="#2473b6", purple="#6851a2", d1="#72696d", d2="#92898a", d3="#a59c9c", d4="#beb5b3", d5="#d2c9c4"),
}

def rgb(h): h = h.lstrip("#"); return [int(h[i:i+2], 16) for i in (0, 2, 4)]
def hexc(c): return "#" + "".join(f"{round(v):02x}" for v in c)
def mix(a, b, t=0.5): return hexc([x + (y - x) * t for x, y in zip(rgb(a), rgb(b))])
def lum(h):
    def ch(v):
        v /= 255
        return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = map(ch, rgb(h)); return 0.2126 * r + 0.7152 * g + 0.0722 * b
def contrast(a, b):
    la, lb = sorted([lum(a), lum(b)], reverse=True); return (la + 0.05) / (lb + 0.05)

report = []
for name, p in P.items():
    light = name.startswith("light")
    # Monokai Pro terminal mapping: blue slot = orange, cyan slot = blue.
    # ANSI 0 is dimmed5 instead of the background so black text stays visible.
    # On light filters, ANSI 8 is dimmed2 (dimmed3 is too faint on the light background).
    black_bright = p["d2"] if light else p["d3"]
    normal = [p["d5"], p["red"], p["green"], p["yellow"], p["orange"], p["purple"], p["blue"], p["text"]]
    bright = [black_bright, p["red"], p["green"], p["yellow"], p["orange"], p["purple"], p["blue"], p["text"]]
    # Whichever of the background or dark text reads better on the orange accent.
    accent_fg = max([p["bg"], p["text"]], key=lambda c: contrast(c, p["orange"]))
    theme = {
        "background": p["bg"],
        "foreground": p["text"],
        "selection": p["d4"] if not light else p["d5"],
        "cursor": p["text"],
        "ansi": normal + bright,
        "colors": {
            "chrome": p["dark1"],
            "canvas": mix(p["dark1"], p["bg"]),
            "accent": p["orange"],
            "accent_foreground": accent_fg,
            "muted": p["d1"] if light else p["d2"],
            "dim": mix(p["d1"], p["d2"]) if light else p["d3"],
            "idle": mix(p["d1"], p["d2"]) if light else p["d3"],
            "working": p["yellow"],
            "blocked": p["red"],
            "done": p["blue"],
        },
    }
    fname = f"monokai-pro.json" if name == "pro" else f"monokai-pro-{name}.json"
    path = os.path.join(OUT, fname)
    with open(path, "w") as f:
        f.write("{\n")
        f.write(f'  "background": "{theme["background"]}",\n')
        f.write(f'  "foreground": "{theme["foreground"]}",\n')
        f.write(f'  "selection": "{theme["selection"]}",\n')
        f.write(f'  "cursor": "{theme["cursor"]}",\n')
        f.write('  "ansi": [\n')
        f.write("    " + ", ".join(f'"{c}"' for c in normal) + ",\n")
        f.write("    " + ", ".join(f'"{c}"' for c in bright) + "\n")
        f.write("  ],\n")
        f.write('  "colors": ' + json.dumps(theme["colors"], indent=4).replace("\n}", "\n  }") + "\n")
        f.write("}\n")
    json.load(open(path))  # sanity: valid JSON
    c = theme["colors"]
    report.append(f'{fname:30} text {contrast(p["text"], p["bg"]):5.1f}  ansi8 {contrast(black_bright, p["bg"]):4.1f}  '
                  f'dim/chrome {contrast(c["dim"], c["chrome"]):4.1f}  muted/chrome {contrast(c["muted"], c["chrome"]):4.1f}  '
                  f'focus {contrast(c["accent"], p["bg"]):4.1f}  accent_fg {contrast(c["accent_foreground"], c["accent"]):4.1f}  '
                  f'yellow {contrast(p["yellow"], p["bg"]):4.1f}')
print("\n".join(report))

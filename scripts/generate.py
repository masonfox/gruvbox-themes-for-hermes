#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Generate every derived artifact from palettes.json (the single source of truth).

Outputs:
  desktop/plugin.js      Hermes Desktop THEMES array + registration code
  skins/<prefix><id>.yaml  CLI/TUI skins, one per variant
  plugin.yaml            manifest (version comes from palettes.json meta)
  README.md              the contrast table between the CONTRAST markers

Usage:
  python3 scripts/generate.py          # write files
  python3 scripts/generate.py --check  # exit 1 if any output would change

Stdlib only. Deterministic: re-running on unchanged input yields no diff.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AA = 4.5
ANSI = ["black", "red", "green", "yellow", "blue", "magenta", "cyan", "white"]
ACCENT_FOR_ANSI = {"red": "red", "green": "green", "yellow": "yellow",
                   "blue": "blue", "magenta": "purple", "cyan": "aqua"}


# ---------------------------------------------------------------- contrast
def _lum(h):
    h = h.lstrip("#")
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    c = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def contrast(a, b):
    hi, lo = sorted([_lum(a), _lum(b)], reverse=True)
    return (hi + 0.05) / (lo + 0.05)


# ---------------------------------------------------------------- derive
def derive(data, v):
    s = v["surface"]
    acc = data["accentSets"][v["accents"]]
    base = s["base"]
    pref = v.get("primaryPreference") or data["primaryPreference"][v["mode"]]
    primary_name = next((n for n in pref if contrast(acc[n], base) >= AA), None)
    if primary_name is not None:
        primary = acc[primary_name]
    elif "primaryFallback" in v:
        # No accent is AA-legible on this background (Gruvbox Material light);
        # use the palette's own foreground tone (fg1) as the brand colour.
        primary_name = v["primaryFallback"]["name"]
        primary = v["primaryFallback"]["color"]
    else:
        best = max(pref, key=lambda n: contrast(acc[n], base))
        raise SystemExit(f"{v['id']}: no accent reaches {AA}:1 against {base} "
                         f"(best: {best} {contrast(acc[best], base):.2f}); add primaryFallback")
    if contrast(primary, base) < AA:
        raise SystemExit(f"{v['id']}: primary {primary} is below {AA}:1 on {base}")

    def on(color):  # readable foreground for a filled surface
        return max([s["base"], v["text"]], key=lambda c: contrast(c, color))

    def pick(*names):  # first accent legible on base, else primary
        for n in names:
            if contrast(acc[n], base) >= AA:
                return acc[n]
        return primary

    nrm = data["accentSets"][v["ansiNormal"]]
    brt = data["accentSets"][v["ansiBright"]]
    term = {"foreground": v["text"], "cursor": primary,
            "selectionBackground": s["overlay"],
            "black": s["base"], "white": v["muted"],
            "brightBlack": v["gray"], "brightWhite": v["text"]}
    for ansi, accent in ACCENT_FOR_ANSI.items():
        term[ansi] = nrm[accent]
        term["bright" + ansi[0].upper() + ansi[1:]] = brt[accent]
    order = ["foreground", "cursor", "selectionBackground"]
    for n in ANSI:
        order += [n]
    for n in ANSI:
        order += ["bright" + n[0].upper() + n[1:]]
    term = {k: term[k] for k in order}

    colors = {
        "background": base, "foreground": v["text"],
        "card": s["raised"], "cardForeground": v["text"],
        "muted": s["overlay"], "mutedForeground": v["muted"],
        "popover": s["raised"], "popoverForeground": v["text"],
        "primary": primary, "primaryForeground": on(primary),
        "secondary": s["overlay"], "secondaryForeground": v["text"],
        "accent": s["overlay"], "accentForeground": v["text"],
        "input": s["raised"], "ring": primary,
        "midground": primary, "midgroundForeground": on(primary),
        "composerRing": primary,
        "border": s["border"],
        "sidebarBackground": s["raised"], "sidebarBorder": s["border"],
        "userBubble": s["overlay"], "userBubbleBorder": s["strong"],
        "destructive": acc["red"], "destructiveForeground": on(acc["red"]),
    }
    skin = {
        "background": base,
        "ui_accent": primary, "banner_accent": primary,
        "banner_title": primary, "banner_text": v["text"],
        "ui_text": v["text"], "ui_label": v["text"],
        "ui_thinking": v["muted"], "banner_dim": v["muted"],
        "banner_border": s["border"], "ui_border": s["border"],
        "ui_tool": pick("aqua", "blue"),
        "prompt": v["text"], "input_rule": primary,
        "response_border": s["border"],
        "status_bar_bg": s["raised"], "status_bar_text": v["text"],
        "status_bar_strong": v["text"], "status_bar_dim": v["muted"],
        "status_bar_good": acc["green"], "status_bar_warn": acc["yellow"],
        "status_bar_bad": acc["orange"], "status_bar_critical": acc["red"],
        "ui_ok": acc["green"], "ui_warn": acc["yellow"], "ui_error": acc["red"],
        "session_label": primary, "session_border": s["border"],
        "completion_menu_bg": s["raised"],
        "completion_menu_current_bg": s["overlay"],
        "selection_bg": s["overlay"], "voice_status_bg": s["raised"],
        "diff_added": acc["green"], "diff_removed": acc["red"],
        "syntax_string": acc["green"], "syntax_number": acc["purple"],
        "syntax_keyword": acc["red"], "syntax_comment": v["muted"],
    }
    return {"primary_name": primary_name, "primary": primary,
            "colors": colors, "terminal": term, "skin": skin, "acc": acc}


# ---------------------------------------------------------------- emitters
def js(value, indent=0):
    pad = "  " * indent
    if isinstance(value, dict):
        inner = "".join(f"{pad}  {k}: {js(x, indent + 1)},\n" for k, x in value.items())
        return "{\n" + inner.rstrip(",\n") + "\n" + pad + "}" if value else "{}"
    if isinstance(value, str):
        return "'" + value.replace("\\", "\\\\").replace("'", "\\'") + "'"
    return json.dumps(value)


PLUGIN_JS_HEAD = """\
// SPDX-License-Identifier: MIT
// GENERATED by scripts/generate.py from palettes.json - do not edit by hand.
// Gruvbox palette (c) Pavel Pertsov, MIT; Gruvbox Material (c) sainnhe, MIT.
// See README.md > Attribution.
import { THEMES_AREA, requestTheme } from '@hermes/plugin-sdk'

const ID = '{id}'
const SKIN_PREFIX = '{skin_prefix}'
const THEME_PREFIX = '{theme_prefix}'

const THEMES = {themes}

const THEME_NAMES = new Set(THEMES.map(t => t.name))
"""

PLUGIN_JS_TAIL = """
// Hermes shares the active appearance across surfaces, and Desktop resolves a
// skin before a contributed theme of the same name. The CLI skins are named
// `gruvbox-<id>`; whenever one becomes active, Desktop follows to the matching
// `gb-<id>` theme (typography and terminal colors included) instead of the
// skin's flat conversion.
function followCliSkins(ctx) {
  if (typeof document === 'undefined' || typeof MutationObserver === 'undefined') return
  const root = document.documentElement
  const follow = () => {
    const active = root.dataset.hermesTheme ?? ''
    if (!active.startsWith(SKIN_PREFIX)) return
    // A saved accent retint renames the skin to <name>-accent-<6hex>.
    const id = active.slice(SKIN_PREFIX.length).replace(/-accent-[0-9a-f]{6}$/, '')
    const theme = THEME_PREFIX + id
    if (THEME_NAMES.has(theme)) requestTheme(theme)
  }
  const observer = new MutationObserver(follow)
  observer.observe(root, { attributes: true, attributeFilter: ['data-hermes-theme'] })
  follow()
  ctx.onDispose(() => observer.disconnect())
}

export default {
  id: ID,
  name: '{label}',
  version: '{version}',
  description: '{count} Gruvbox palettes (Gruvbox, Neutral, Gruvbox Material) for Hermes Desktop.',
  register(ctx) {
    ctx.registerMany(THEMES.map(t => ({
      id: t.name,
      area: THEMES_AREA,
      data: {
        ...t,
        colors: { ...t.colors },
        // Each variant is a single fixed palette for both modes.
        darkColors: { ...t.colors },
        typography: { ...t.typography },
        terminal: { ...t.terminal },
        darkTerminal: { ...t.terminal }
      }
    })))
    followCliSkins(ctx)
  }
}
"""


def render_plugin_js(data, derived):
    m = data["meta"]
    themes = []
    for v in data["variants"]:
        d = derived[v["id"]]
        themes.append({
            "name": m["themePrefix"] + v["id"], "label": v["label"],
            "description": v["description"], "colors": d["colors"],
            "typography": data["typography"], "terminal": d["terminal"],
        })
    head = (PLUGIN_JS_HEAD.replace("{id}", m["id"])
            .replace("{skin_prefix}", m["skinPrefix"])
            .replace("{theme_prefix}", m["themePrefix"])
            .replace("{themes}", themes_to_list(themes)))
    tail = (PLUGIN_JS_TAIL.replace("{label}", m["label"])
            .replace("{version}", m["version"])
            .replace("{count}", str(len(data["variants"]))))
    return head + tail


def themes_to_list(themes):
    out = "[\n"
    for i, t in enumerate(themes):
        body = js(t, 1)
        out += "  " + body + (",\n" if i < len(themes) - 1 else "\n")
    return out + "]"


def render_skin(data, v, d):
    m = data["meta"]
    name = m["skinPrefix"] + v["id"]
    lines = [
        "# SPDX-License-Identifier: MIT",
        "# GENERATED by scripts/generate.py from palettes.json - do not edit by hand.",
        f"# {v['label']}. Primary accent: {d['primary_name']} ({d['primary']}).",
        f"name: {name}",
        f"description: {v['description']}",
        "",
        "colors:",
    ]
    lines += [f'  {k}: "{x}"' for k, x in d["skin"].items()]
    lines += ["", "branding:", "  agent_name: Hermes Agent",
              '  prompt_symbol: "\u276f"', '  help_header: "(^_^)? Commands"',
              "", 'tool_prefix: "\u250a"', ""]
    return "\n".join(lines)


def render_manifest(data):
    m = data["meta"]
    return "\n".join([
        "# SPDX-License-Identifier: MIT",
        "# GENERATED by scripts/generate.py from palettes.json - do not edit by hand.",
        f"name: {m['id']}",
        f"label: {m['label']}",
        f"version: {m['version']}",
        "manifest_version: 2",
        "api_version: 1",
        f'description: "{len(data["variants"])} Gruvbox themes for Hermes Desktop plus matching CLI/TUI skins."',
        f"author: {m['author']}",
        "license: MIT",
        f"homepage: {m['homepage']}",
        "tags: [desktop, themes, appearance, skins]",
        'requires_hermes: ">=0.21.3"',
        "",
    ])


def render_contrast_table(data, derived):
    hdr = ("| Variant | Background | Text | Muted | Primary (chosen) | Red | Green | Yellow | Blue | Purple | Aqua | Orange |\n"
           "|---|---|---|---|---|---|---|---|---|---|---|---|\n")
    rows = []

    def cell(c, bg, bold=False):
        r = contrast(c, bg)
        txt = f"{int(r * 10) / 10:.1f}" + ("" if r >= AA else "\u2020")
        return f"**{txt}**" if bold else txt

    for v in data["variants"]:
        d = derived[v["id"]]
        bg = v["surface"]["base"]
        acc = d["acc"]
        row = [f"`{data['meta']['skinPrefix']}{v['id']}`", f"`{bg}`",
               cell(v["text"], bg), cell(v["muted"], bg),
               f"{d['primary_name']} `{d['primary']}` " + cell(d["primary"], bg, True)]
        row += [cell(acc[n], bg) for n in ["red", "green", "yellow", "blue", "purple", "aqua", "orange"]]
        rows.append("| " + " | ".join(row) + " |")
    return hdr + "\n".join(rows) + "\n"


MARK = re.compile(r"(<!-- CONTRAST:BEGIN -->\n).*?(<!-- CONTRAST:END -->)", re.S)


def main():
    check = "--check" in sys.argv
    data = json.loads((ROOT / "palettes.json").read_text(encoding="utf-8"))
    derived = {v["id"]: derive(data, v) for v in data["variants"]}
    outputs = {
        ROOT / "desktop" / "plugin.js": render_plugin_js(data, derived),
        ROOT / "plugin.yaml": render_manifest(data),
    }
    for v in data["variants"]:
        outputs[ROOT / "skins" / f"{data['meta']['skinPrefix']}{v['id']}.yaml"] = \
            render_skin(data, v, derived[v["id"]])
    readme = ROOT / "README.md"
    if readme.exists():
        text = readme.read_text(encoding="utf-8")
        table = render_contrast_table(data, derived)
        if not MARK.search(text):
            raise SystemExit("README.md is missing the CONTRAST markers")
        outputs[readme] = MARK.sub(lambda mo: mo.group(1) + table + mo.group(2), text)

    changed = []
    for path, content in outputs.items():
        old = path.read_text(encoding="utf-8") if path.exists() else None
        if old != content:
            changed.append(path.relative_to(ROOT).as_posix())
            if not check:
                path.parent.mkdir(parents=True, exist_ok=True)
                with open(path, "w", encoding="utf-8", newline="\n") as fh:
                    fh.write(content)
    expected = {p.name for p in outputs if p.parent.name == "skins"}
    stale = [p for p in (ROOT / "skins").glob("*.yaml") if p.name not in expected] \
        if (ROOT / "skins").exists() else []
    for p in stale:
        changed.append("stale:" + p.name)
        if not check:
            p.unlink()
    print(f"{'would change' if check else 'wrote'}: {len(changed)} file(s)")
    for c in changed:
        print("  ", c)
    if check and changed:
        sys.exit(1)


if __name__ == "__main__":
    main()

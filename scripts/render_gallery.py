#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Render the README gallery screenshots from skins/*.yaml.

Each image is the same scene (prompt, tool call, code block, diff, status bar)
painted with the skin's own colour keys in a monospace terminal mock-up, then
captured with headless Chrome. It is a faithful colour rendering of the skin,
not a capture of the live Hermes TUI.

Usage:  python3 scripts/render_gallery.py [--chrome PATH] [variant ...]
Needs Google Chrome (or Chromium). Stdlib only. Output: images/<variant>.png
"""
import html
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CHROME_CANDIDATES = [
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "google-chrome", "chromium", "chrome",
]
W, H = 960, 600


def load_skin(path):
    colors, branding, top = {}, {}, {}
    section = None
    for line in path.read_text().splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        m = re.match(r'^(\s*)([\w]+):\s*(.*)$', line)
        if not m:
            continue
        indent, key, val = m.groups()
        val = val.strip().strip('"')
        if not indent:
            section = key if not val else None
            if val:
                top[key] = val
        elif section == "colors":
            colors[key] = val
        elif section == "branding":
            branding[key] = val
    return top, colors, branding


def scene(top, c, b):
    e = html.escape
    sym = b.get("prompt_symbol", ">")
    tp = top.get("tool_prefix", "|")
    s = lambda col, t: f'<span style="color:{col}">{e(t)}</span>'
    lines = [
        s(c["banner_title"], "Hermes Agent") + s(c["banner_dim"], "  ·  " + top["name"]),
        s(c["banner_border"], "─" * 96),
        "",
        s(c["session_label"], sym + " ") + s(c["prompt"], "add a retry helper to fetch_user and show me the diff"),
        "",
        s(c["ui_thinking"], "  thinking… the request fails on transient 5xx; a bounded backoff fits"),
        "",
        s(c["ui_tool"], f"  {tp} read_file  ") + s(c["ui_text"], "api/client.py"),
        s(c["ui_tool"], f"  {tp} patch      ") + s(c["ui_text"], "api/client.py ") + s(c["ui_ok"], "✓ applied"),
        s(c["ui_tool"], f"  {tp} terminal   ") + s(c["ui_text"], "pytest -q ") + s(c["ui_ok"], "12 passed") + s(c["ui_warn"], ", 1 warning"),
        "",
        s(c["response_border"], "╭─ ") + s(c["banner_accent"], "Hermes") + s(c["response_border"], " " + "─" * 86),
        s(c["ui_text"], "  Added bounded exponential backoff. Here's the helper:"),
        "",
        "    " + s(c["syntax_keyword"], "def ") + s(c["ui_text"], "fetch_user(uid, retries=") + s(c["syntax_number"], "3") + s(c["ui_text"], "):"),
        "        " + s(c["syntax_comment"], "# retry on 5xx only, 0.5s * 2^n"),
        "        " + s(c["syntax_keyword"], "for ") + s(c["ui_text"], "n ") + s(c["syntax_keyword"], "in ") + s(c["ui_text"], "range(retries):"),
        "            " + s(c["syntax_keyword"], "try") + s(c["ui_text"], ": ") + s(c["syntax_keyword"], "return ") + s(c["ui_text"], "get(f") + s(c["syntax_string"], '"/users/{uid}"') + s(c["ui_text"], ")"),
        "",
        s(c["diff_removed"], "  - return get(f\"/users/{uid}\")"),
        s(c["diff_added"], "  + return with_retry(lambda: get(f\"/users/{uid}\"))"),
        s(c["response_border"], "╰" + "─" * 95),
        "",
        s(c["input_rule"], "─" * 96),
        s(c["session_label"], sym + " ") + s(c["ui_thinking"], "type a message"),
    ]
    status = (s(c["status_bar_strong"], " Hermes ") + s(c["status_bar_dim"], "│ ") +
              s(c["status_bar_text"], "claude-sonnet ") + s(c["status_bar_dim"], "│ ") +
              s(c["status_bar_good"], "● ok ") + s(c["status_bar_warn"], "● warn ") +
              s(c["status_bar_bad"], "● slow ") + s(c["status_bar_critical"], "● crit ") +
              s(c["status_bar_dim"], "│ ctx 41%"))
    return "\n".join(lines), status


def page(top, c, b):
    body, status = scene(top, c, b)
    return f"""<!doctype html><meta charset=utf-8><style>
html,body{{margin:0;background:{c['background']}}}
.t{{width:{W}px;height:{H}px;box-sizing:border-box;position:relative;overflow:hidden;
font:15px/1.38 Menlo,'SF Mono',Consolas,'DejaVu Sans Mono',monospace}}
pre{{margin:0;padding:18px 24px;font:inherit;white-space:pre}}
.sb{{position:absolute;left:0;right:0;bottom:0;padding:6px 24px;background:{c['status_bar_bg']};white-space:pre}}
</style><div class=t><pre>{body}</pre><div class=sb>{status}</div></div>"""


def find_chrome(arg):
    import shutil
    for cand in ([arg] if arg else []) + CHROME_CANDIDATES:
        if cand and (Path(cand).exists() or shutil.which(cand)):
            return cand
    sys.exit("Chrome/Chromium not found; pass --chrome PATH")


def main():
    args = sys.argv[1:]
    chrome = None
    if "--chrome" in args:
        i = args.index("--chrome")
        chrome = args[i + 1]
        del args[i:i + 2]
    chrome = find_chrome(chrome)
    (ROOT / "images").mkdir(exist_ok=True)
    skins = sorted((ROOT / "skins").glob("*.yaml"))
    for sk in skins:
        if args and sk.stem not in args and sk.stem.removeprefix("gruvbox-") not in args:
            continue
        top, c, b = load_skin(sk)
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "s.html"
            f.write_text(page(top, c, b))
            out = ROOT / "images" / f"{sk.stem}.png"
            subprocess.run([chrome, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                            f"--window-size={W},{H}", f"--screenshot={out}", f.as_uri()],
                           check=True, capture_output=True)
        print(f"{out.relative_to(ROOT)}  {out.stat().st_size // 1024} KB")


if __name__ == "__main__":
    main()

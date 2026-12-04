#!/usr/bin/env python3
"""PR gate: every change to main must bump the version.

Compares the version in this checkout against the base branch and against
existing vX.Y.Z tags; fails with instructions unless it is strictly greater.

Source of truth for the release is `version: X.Y.Z` in plugin.yaml (plain
semver, no "v" prefix, no prerelease suffix). plugin.yaml is GENERATED from
palettes.json, so the bump is made in palettes.json (meta.version) and
`python3 scripts/generate.py` regenerates plugin.yaml and desktop/plugin.js.
palettes.json and desktop/plugin.js must agree with plugin.yaml.

Usage: python3 scripts/check_version_bump.py [base_ref]
       (default: $BASE_REF, else origin/main). Run from the repo root with the
       base ref and tags fetched (actions/checkout fetch-depth: 0). Stdlib only.
"""
import json
import os
import re
import subprocess
import sys

SEMVER = re.compile(r"^(\d+)\.(\d+)\.(\d+)$")
YAML_VERSION = re.compile(r"""^version:\s*["']?([^"'\s#]+)["']?\s*$""", re.M)
JS_VERSION = re.compile(r"""^\s*version:\s*'([^']+)'""", re.M)


def parse(text):
    m = SEMVER.match(text.strip())
    return tuple(int(x) for x in m.groups()) if m else None


def show(v):
    return ".".join(map(str, v))


def git(*args):
    return subprocess.run(["git", *args], check=True, capture_output=True, text=True).stdout


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def main(argv):
    base_ref = argv[1] if len(argv) > 1 else os.environ.get("BASE_REF") or "origin/main"

    m = YAML_VERSION.search(read("plugin.yaml"))
    head_raw = m.group(1) if m else None
    head = parse(head_raw) if head_raw else None
    if not head:
        print(f"::error file=plugin.yaml::plugin.yaml version \"{head_raw or '(missing)'}\" is not plain semver X.Y.Z")
        print('Set meta.version to X.Y.Z in palettes.json (no "v" prefix, no prerelease suffix) and run `python3 scripts/generate.py`.')
        return 1

    problems = []
    others = {"palettes.json": json.loads(read("palettes.json"))["meta"]["version"]}
    js = JS_VERSION.search(read("desktop/plugin.js"))
    others["desktop/plugin.js"] = js.group(1) if js else None
    for name, v in others.items():
        if v != head_raw:
            problems.append((f"{name} says {v}, plugin.yaml says {head_raw}.",
                             "Set meta.version in palettes.json and run `python3 scripts/generate.py` so every file agrees."))

    try:
        bm = YAML_VERSION.search(git("show", f"{base_ref}:plugin.yaml"))
    except subprocess.CalledProcessError as e:
        print(f"::error::Cannot read plugin.yaml from {base_ref}: {(e.stderr or str(e)).strip()}")
        print("The check needs the base branch fetched (actions/checkout with fetch-depth: 0).")
        return 1
    base_raw = bm.group(1) if bm else None
    base = parse(base_raw) if base_raw else None
    if not base:
        print(f'::error::Base version "{base_raw}" on {base_ref} is not plain semver; fix it on main first.')
        return 1

    suggest = f"{base[0]}.{base[1]}.{base[2] + 1}"
    fix_hint = (
        f"Bump the version to a number greater than {show(base)} (for example {suggest}):\n"
        f"  1. edit meta.version in palettes.json  (\"version\": \"{suggest}\")\n"
        "  2. run `python3 scripts/generate.py`    (regenerates plugin.yaml and desktop/plugin.js)\n"
        "  3. commit palettes.json, plugin.yaml and desktop/plugin.js"
    )

    if head == base:
        problems.append((f"Version not bumped: this PR is still at {show(head)}, the same as {base_ref}.", fix_hint))
    elif head < base:
        problems.append((f"Version went backwards: this PR has {show(head)} but {base_ref} is already at {show(base)}.", fix_hint))

    tags = [(t, parse(t[1:])) for t in git("tag", "--list", "v*").split()]
    tags = [(t, v) for t, v in tags if v]
    if any(v == head for _, v in tags):
        problems.append((f"Tag v{show(head)} already exists, so {show(head)} has already been released.", fix_hint))
    elif tags:
        top_tag, top = max(tags, key=lambda x: x[1])
        if head < top:
            problems.append((f"Version {show(head)} is lower than the existing tag {top_tag}.", fix_hint))

    if problems:
        for title, hint in problems:
            print(f"::error file=plugin.yaml::{title}")
            print(f"{title}\n{hint}\n", file=sys.stderr)
        return 1

    clash = f", no clash with {len(tags)} tag(s)" if tags else ""
    print(f"version OK: {show(head)} > {show(base)} ({base_ref}){clash}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

## Why

Mason wants Gruvbox across Hermes: the Desktop app and the CLI/TUI. Hermes ships
no Gruvbox, and the community pack `mykeura/minimalist-themes-for-hermes` shows
the plugin shape (Desktop `THEMES` + matching skins) but is a hand-maintained
copy of every palette in two places.

## What Changes

- New Hermes plugin `gruvbox-themes` shipping 14 variants as both Desktop themes
  (`desktop/plugin.js`) and CLI/TUI skins (`skins/gruvbox-*.yaml`).
- `palettes.json` is the single source of truth; `scripts/generate.py` emits
  `desktop/plugin.js`, `skins/*.yaml`, `plugin.yaml` and the README contrast table.
  `--check` mode fails when committed outputs drift.
- Variants: Gruvbox dark/light x hard/medium/soft (6); Neutral dark/light (2);
  Gruvbox Material dark/light x hard/medium/soft (6).
- WCAG AA (>= 4.5:1) enforced by the generator for the primary/brand colour.

## Non-goals

- No bundled fonts (system font stacks only).
- No auto-activation of any skin; users choose.
- No re-tinting of upstream palette values; only *which* palette entry is used
  as primary is chosen by the generator.
- No banner art / ASCII logo overrides (skins inherit the Hermes default art).

## Impact

New repo content only. No Hermes core change.

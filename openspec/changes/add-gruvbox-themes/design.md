## Context

Hermes plugins can contribute Desktop themes (JS, `@hermes/plugin-sdk`
`THEMES_AREA` + `requestTheme`) and CLI/TUI skins (YAML). The reference pack
duplicates each palette by hand across both. We generate instead.

## Decisions

1. **Single source:** `palettes.json` -> `scripts/generate.py` (stdlib Python,
   deterministic). Generated files carry a "GENERATED - do not edit" header.
   `__init__.py` stays hand-written and inert (`register(ctx)` does nothing).
2. **Naming:** skins are `gruvbox-<id>` (collision-safe, matches the reference
   pack's convention). Desktop theme ids are `gb-<id>`, because Desktop resolves
   a skin before a contributed theme of the same name; a runtime bridge
   (`followCliSkins`) maps an active `gruvbox-<id>` skin to its `gb-<id>` theme so
   Desktop gets full typography/terminal colours.
3. **Palette sources:** morhetz/gruvbox `colors/gruvbox.vim` (MIT) for the core
   and neutral sets; sainnhe/gruvbox-material `autoload/gruvbox_material.vim`
   (MIT), palette `material`, for the Material variants (background ladders
   bg0/bg1/bg3/bg5, foreground fg0, grey0-2, accents).
4. **Surface ladder:** base / raised / overlay / border / strong. Core variants
   use gruvbox bg + dark1..dark4 (dark) or light1..light4 (light); Material uses
   bg0/bg1/bg3/bg5 + grey0.
5. **Terminal ANSI:** black = base, white = muted, brightBlack = gray,
   brightWhite = text. Dark core: normal = neutral accents, bright = bright
   accents. Light core: faded for both (neutral yellow/aqua are illegible on
   cream). Neutral variants: normal = neutral; bright = bright (dark) / faded (light).
6. **Both modes:** each variant is one fixed palette (`darkColors` = `colors`),
   as in the reference pack.
7. **Contrast policy:** the generator picks the *primary* as the first accent in
   a per-mode preference order with >= 4.5:1 against the base background
   (dark: orange, yellow, aqua...; light: orange, blue, aqua...). If none
   qualifies (Material light soft) it uses the palette's fg1 tone (`#4f3829`).
   It aborts if the result is below 4.5:1. Muted text on light variants uses
   gruvbox fg3 `#665c54` rather than fg4 `#7c6f64` (4.3:1 < AA). Other accents
   (status/syntax colours) are kept as upstream values and reported in the
   README table; sub-4.5 ones are marked with a dagger. These are
   upstream-faithful; we do not alter palette hex values.
8. **Fonts:** system stacks only.

## Risks

- Several upstream accents (light yellow, Material light accents) are below AA
  as text; flagged in the table, not altered.
- Desktop theme rendering was verified structurally (`node --check`,
  `hermes plugins validate`), not visually in the Desktop app.

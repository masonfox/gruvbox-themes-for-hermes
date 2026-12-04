## ADDED Requirements

### Requirement: Fourteen Gruvbox variants
The plugin SHALL provide 14 variants: Gruvbox dark and light each at hard,
medium and soft contrast; Neutral dark and light; and Gruvbox Material dark and
light each at hard, medium and soft.

#### Scenario: Skins listed
- **WHEN** the plugin's skins are present in a Hermes skins directory
- **THEN** `hermes skin list` shows 14 skins, each named `gruvbox-*`

#### Scenario: Desktop themes registered
- **WHEN** Hermes Desktop loads the plugin
- **THEN** 14 themes with ids `gb-*` are registered in the themes area

### Requirement: Single source of truth
All palette data SHALL live in `palettes.json`. `desktop/plugin.js`,
`skins/*.yaml`, `plugin.yaml` and the README contrast table SHALL be generated
by `scripts/generate.py`.

#### Scenario: No drift
- **WHEN** `python3 scripts/generate.py` is re-run on a clean checkout
- **THEN** `git diff` is empty and `--check` exits 0

### Requirement: Accessible primary colour
The primary/brand colour of every variant SHALL have a contrast ratio of at
least 4.5:1 against that variant's base background.

#### Scenario: Generator enforces AA
- **WHEN** no candidate reaches 4.5:1 and no explicit fallback is declared
- **THEN** the generator aborts with an error

### Requirement: System fonts only
The plugin SHALL NOT bundle fonts; typography uses system font stacks.

### Requirement: No auto-activation
Installing or enabling the plugin SHALL NOT change the active skin or theme.

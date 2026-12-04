## 1. Source of truth
- [x] 1.1 Fetch Gruvbox Material palette from sainnhe/gruvbox-material and record source
- [x] 1.2 Write palettes.json (14 variants)

## 2. Generator
- [x] 2.1 scripts/generate.py emits plugin.js, skins, plugin.yaml, README table
- [x] 2.2 AA enforcement for primary, `--check` mode

## 3. Plugin shell
- [x] 3.1 Inert `__init__.py`, generated plugin.yaml, followCliSkins bridge

## 4. Docs
- [x] 4.1 README (install, enable, skins, per-profile, contrast table, attribution)
- [x] 4.2 LICENSE/attribution for gruvbox and gruvbox-material

## 5. Verify
- [x] 5.1 `node --check desktop/plugin.js`, `hermes plugins validate .`
- [x] 5.2 Install into an isolated HERMES_HOME; `hermes skin list` shows 14
- [x] 5.3 Generator re-run: no diff

# Gruvbox Themes for Hermes

14 [Gruvbox](https://github.com/morhetz/gruvbox) palettes for [Hermes](https://hermes-agent.nousresearch.com), as **Desktop themes** and matching **CLI/TUI skins**. System fonts only.

| Family | Variants |
|---|---|
| Gruvbox | dark / light × hard / medium / soft (6) |
| Neutral | dark / light, medium background, neutral accents (2) |
| Gruvbox Material ([sainnhe](https://github.com/sainnhe/gruvbox-material)) | dark / light × hard / medium / soft (6) |

Skins are named `gruvbox-<variant>` (e.g. `gruvbox-dark-medium`, `gruvbox-material-light-soft`); Desktop themes are `gb-<variant>` and are labelled "Gruvbox ..." in the picker.

## Install

```sh
hermes plugins install masonfox/hermes-gruvbox --no-enable
hermes plugins enable gruvbox-themes
```

The repo is `hermes-gruvbox`, but the installed plugin keeps the manifest name `gruvbox-themes` (Hermes names the plugin directory from `plugin.yaml`, not the repo), so existing installs, enable state and skin paths keep working.

Installing never activates a theme. The plugin registers the Desktop themes; pick one in Hermes Desktop's theme picker.

### CLI / TUI skins

Skins are plain YAML. Copy them into your Hermes home's `skins/` directory, then select one:

```sh
cp ~/.hermes/plugins/gruvbox-themes/skins/*.yaml ~/.hermes/skins/
hermes skin list
hermes skin use gruvbox-dark-medium
```

When a `gruvbox-*` skin is active, Desktop follows to the matching full `gb-*` theme automatically.

### Per profile

Hermes profiles have their own home directory. For a profile, install/enable with that profile active (`hermes -p <profile> plugins install ...`) and copy the skins into **that profile's** `skins/` directory (`~/.hermes/profiles/<profile>/skins/`).

## Contrast (WCAG)

Ratios are against each variant's base background. Values below 4.5:1 carry a †. The generator **enforces ≥ 4.5:1 for the primary** (brand/accent colour used for buttons, focus rings, prompt chrome) and aborts otherwise; it picks the first accent that passes from a per-mode preference list (dark: orange, yellow, aqua, …; light: orange, blue, aqua, …). Material light soft has no passing accent, so it uses Material's own fg1 tone `#4f3829`. Muted text on light variants uses gruvbox fg3 `#665c54` (fg4 `#7c6f64` is 4.3:1). Upstream palette values are never altered, so some secondary accents (status/syntax colours, e.g. light-theme yellow) stay below AA exactly as upstream defines them.

<!-- CONTRAST:BEGIN -->
| Variant | Background | Text | Muted | Primary (chosen) | Red | Green | Yellow | Blue | Purple | Aqua | Orange |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `gruvbox-dark-hard` | `#1d2021` | 11.9 | 5.8 | orange `#fe8019` **6.4** | 4.7 | 7.9 | 9.6 | 6.0 | 5.9 | 7.7 | 6.4 |
| `gruvbox-dark-medium` | `#282828` | 10.7 | 5.3 | orange `#fe8019` **5.8** | 4.2† | 7.1 | 8.6 | 5.4 | 5.3 | 7.0 | 5.8 |
| `gruvbox-dark-soft` | `#32302f` | 9.5 | 4.7 | orange `#fe8019` **5.1** | 3.8† | 6.3 | 7.7 | 4.8 | 4.7 | 6.2 | 5.1 |
| `gruvbox-light-hard` | `#f9f5d7` | 10.5 | 5.9 | orange `#af3a03` **5.5** | 7.8 | 4.4† | 3.4† | 5.9 | 6.1 | 4.5 | 5.5 |
| `gruvbox-light-medium` | `#fbf1c7` | 10.2 | 5.7 | orange `#af3a03` **5.3** | 7.5 | 4.2† | 3.3† | 5.8 | 5.9 | 4.4† | 5.3 |
| `gruvbox-light-soft` | `#f2e5bc` | 9.2 | 5.1 | orange `#af3a03` **4.8** | 6.8 | 3.8† | 3.0† | 5.2 | 5.3 | 3.9† | 4.8 |
| `gruvbox-neutral-dark` | `#282828` | 10.7 | 5.3 | yellow `#d79921` **5.9** | 2.6† | 4.7 | 5.9 | 3.4† | 3.4† | 4.6 | 3.8† |
| `gruvbox-neutral-light` | `#fbf1c7` | 10.2 | 5.7 | red `#cc241d` **4.8** | 4.8 | 2.7† | 2.1† | 3.7† | 3.7† | 2.7† | 3.4† |
| `gruvbox-material-dark-hard` | `#1d2021` | 9.0 | 5.8 | orange `#e78a4e` **6.3** | 5.2 | 7.4 | 7.4 | 6.6 | 5.9 | 6.9 | 6.3 |
| `gruvbox-material-dark-medium` | `#282828` | 8.1 | 5.3 | orange `#e78a4e` **5.7** | 4.7 | 6.7 | 6.6 | 5.9 | 5.3 | 6.2 | 5.7 |
| `gruvbox-material-dark-soft` | `#32302f` | 7.2 | 4.7 | orange `#e78a4e` **5.0** | 4.1† | 5.9 | 5.9 | 5.2 | 4.7 | 5.5 | 5.0 |
| `gruvbox-material-light-hard` | `#f9f5d7` | 7.6 | 5.9 | blue `#45707a` **4.9** | 4.3† | 4.3† | 3.5† | 4.9 | 4.5 | 4.4† | 3.8† |
| `gruvbox-material-light-medium` | `#fbf1c7` | 7.3 | 5.7 | blue `#45707a` **4.8** | 4.2† | 4.2† | 3.4† | 4.8 | 4.4† | 4.3† | 3.7† |
| `gruvbox-material-light-soft` | `#f2e5bc` | 6.6 | 5.1 | fg1 `#4f3829` **8.6** | 3.8† | 3.8† | 3.1† | 4.3† | 4.0† | 3.9† | 3.3† |
<!-- CONTRAST:END -->

## Development

`palettes.json` is the single source of truth. Never edit `desktop/plugin.js`, `skins/*.yaml`, `plugin.yaml` or the table above by hand:

```sh
python3 scripts/generate.py          # regenerate
python3 scripts/generate.py --check  # CI: fail if outputs drift
node --check desktop/plugin.js
hermes plugins validate .
```

The design lives in `openspec/changes/add-gruvbox-themes/`.

## Releasing

Every merge to `main` is tagged and released automatically; the version is the
only thing you manage.

1. Bump `meta.version` in `palettes.json` (plain `X.Y.Z`, no `v` prefix).
2. Run `python3 scripts/generate.py` (rewrites `plugin.yaml` and `desktop/plugin.js`).
3. Commit all three files with your change.

CI on pull requests (`version-bump`) fails unless the version is strictly greater
than `main` and than every existing `vX.Y.Z` tag. On push to `main`, the `release`
workflow creates an annotated tag `vX.Y.Z` and a GitHub Release with generated
notes; it is safe to re-run and never moves an existing tag. Check locally with
`python3 scripts/check_version_bump.py origin/main`.

## Attribution

- **Gruvbox** palette © Pavel Pertsov ([morhetz/gruvbox](https://github.com/morhetz/gruvbox)), MIT.
- **Gruvbox Material** palette © 2020 sainnhe ([sainnhe/gruvbox-material](https://github.com/sainnhe/gruvbox-material), `autoload/gruvbox_material.vim`, palette `material`), MIT.
- Plugin structure modelled on [mykeura/minimalist-themes-for-hermes](https://github.com/mykeura/minimalist-themes-for-hermes).

Full notices in [NOTICE.md](NOTICE.md). This repository is MIT ([LICENSE](LICENSE)).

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
hermes plugins install masonfox/gruvbox-themes-for-hermes --no-enable
hermes plugins enable gruvbox-themes
```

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

## Gallery

Every variant rendered from its own skin colours with the same scene (prompt, tool calls, code block, diff, status bar). These are colour-accurate mock-ups produced by [`scripts/render_gallery.py`](scripts/render_gallery.py), not captures of the live Hermes TUI or Desktop. Click an image for full size.

### Gruvbox

| | Hard | Medium | Soft |
|---|:-:|:-:|:-:|
| **Dark** | [<img src="images/gruvbox-dark-hard.png" width="300" alt="gruvbox-dark-hard">](images/gruvbox-dark-hard.png)<br>`gruvbox-dark-hard` | [<img src="images/gruvbox-dark-medium.png" width="300" alt="gruvbox-dark-medium">](images/gruvbox-dark-medium.png)<br>`gruvbox-dark-medium` | [<img src="images/gruvbox-dark-soft.png" width="300" alt="gruvbox-dark-soft">](images/gruvbox-dark-soft.png)<br>`gruvbox-dark-soft` |
| **Light** | [<img src="images/gruvbox-light-hard.png" width="300" alt="gruvbox-light-hard">](images/gruvbox-light-hard.png)<br>`gruvbox-light-hard` | [<img src="images/gruvbox-light-medium.png" width="300" alt="gruvbox-light-medium">](images/gruvbox-light-medium.png)<br>`gruvbox-light-medium` | [<img src="images/gruvbox-light-soft.png" width="300" alt="gruvbox-light-soft">](images/gruvbox-light-soft.png)<br>`gruvbox-light-soft` |

### Gruvbox Material

| | Hard | Medium | Soft |
|---|:-:|:-:|:-:|
| **Dark** | [<img src="images/gruvbox-material-dark-hard.png" width="300" alt="gruvbox-material-dark-hard">](images/gruvbox-material-dark-hard.png)<br>`gruvbox-material-dark-hard` | [<img src="images/gruvbox-material-dark-medium.png" width="300" alt="gruvbox-material-dark-medium">](images/gruvbox-material-dark-medium.png)<br>`gruvbox-material-dark-medium` | [<img src="images/gruvbox-material-dark-soft.png" width="300" alt="gruvbox-material-dark-soft">](images/gruvbox-material-dark-soft.png)<br>`gruvbox-material-dark-soft` |
| **Light** | [<img src="images/gruvbox-material-light-hard.png" width="300" alt="gruvbox-material-light-hard">](images/gruvbox-material-light-hard.png)<br>`gruvbox-material-light-hard` | [<img src="images/gruvbox-material-light-medium.png" width="300" alt="gruvbox-material-light-medium">](images/gruvbox-material-light-medium.png)<br>`gruvbox-material-light-medium` | [<img src="images/gruvbox-material-light-soft.png" width="300" alt="gruvbox-material-light-soft">](images/gruvbox-material-light-soft.png)<br>`gruvbox-material-light-soft` |

### Neutral

| Dark | Light |
|:-:|:-:|
| [<img src="images/gruvbox-neutral-dark.png" width="440" alt="gruvbox-neutral-dark">](images/gruvbox-neutral-dark.png)<br>`gruvbox-neutral-dark` | [<img src="images/gruvbox-neutral-light.png" width="440" alt="gruvbox-neutral-light">](images/gruvbox-neutral-light.png)<br>`gruvbox-neutral-light` |

## Development

`palettes.json` is the single source of truth. Never edit `desktop/plugin.js`, `skins/*.yaml`, `plugin.yaml` or the table above by hand:

```sh
python3 scripts/generate.py          # regenerate
python3 scripts/generate.py --check  # CI: fail if outputs drift
node --check desktop/plugin.js
hermes plugins validate .
python3 scripts/render_gallery.py    # re-render images/ (needs Chrome)
```

The design lives in `openspec/changes/add-gruvbox-themes/`.

## Attribution

- **Gruvbox** palette © Pavel Pertsov ([morhetz/gruvbox](https://github.com/morhetz/gruvbox)), MIT.
- **Gruvbox Material** palette © 2020 sainnhe ([sainnhe/gruvbox-material](https://github.com/sainnhe/gruvbox-material), `autoload/gruvbox_material.vim`, palette `material`), MIT.
- Plugin structure modelled on [mykeura/minimalist-themes-for-hermes](https://github.com/mykeura/minimalist-themes-for-hermes).

Full notices in [NOTICE.md](NOTICE.md). This repository is MIT ([LICENSE](LICENSE)).

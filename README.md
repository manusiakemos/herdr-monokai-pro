# Monokai Pro for Herdr

Monokai Pro's filters as [Herdr](https://herdr.dev) themes: sidebar, tabs, panes and every terminal. They work in any layout, including Herdr's own `main`.

| Theme | Filter | Background |
|---|---|---|
| `monokai-pro` | Pro | `#2d2a2e` |
| `monokai-pro-classic` | Classic | `#272822` |
| `monokai-pro-machine` | Machine | `#273136` |
| `monokai-pro-octagon` | Octagon | `#282a3a` |
| `monokai-pro-ristretto` | Ristretto | `#2c2525` |
| `monokai-pro-spectrum` | Spectrum | `#222222` |
| `monokai-pro-light` | Light | `#faf4f2` |
| `monokai-pro-light-sun` | Light (Sun) | `#f8efe7` |

Just JSON files: no layouts, no mods, nothing runs.

## Install

In Herdr, ask your agent:

```text
Read ~/.config/herdr-app/AGENTS.md, then add these themes: github.com/manusiakemos/herdr-monokai-pro
```

Or by hand:

```sh
git clone https://github.com/manusiakemos/herdr-monokai-pro
cd herdr-monokai-pro
cp -n themes/*.json ~/.config/herdr-app/themes/
herdr-app do app.theme --name monokai-pro-octagon
```

`cp -n` never overwrites your files. Pick any of them later in Settings → Look.

### Light and dark

`app.theme` sets the half of the layout's theme that matches the theme's lightness. To follow the system appearance, pick one dark and one light theme:

```sh
herdr-app do app.theme --name monokai-pro-octagon
herdr-app do app.theme --name monokai-pro-light
```

If `~/.config/herdr-app/settings.json` has `"appearance": "dark"`, the light half never shows; remove it to follow the system.

### Remove

Pick another theme in Settings → Look, then delete `~/.config/herdr-app/themes/monokai-pro*.json`.

## Colors

Each theme sets the terminal palette and a few panel colors; Herdr derives the rest (raised, popover, border, hover).

- **Sidebar and bars** (`chrome`) use the filter's `dark1`; the space between panes (`canvas`) sits halfway between it and the background.
- **Terminal colors** follow Monokai Pro's own mapping: ANSI blue is the filter's orange and ANSI cyan is its blue.
- **Agents:** yellow while working, red when they need you, the filter's blue when done.
- **Focus ring:** the filter's orange, a color no agent state uses.
- **Secondary text** (`muted`, `dim`, `idle`) uses the filter's dimmed shades.

Changes from the stock palette:

- **ANSI 0 is `dimmed5`, not the background.** Stock Monokai Pro makes black the background color, so black text vanished.
- **`done` is set explicitly.** Herdr derives it from ANSI 4, which is orange here.
- **Light filters:** ANSI 8 is `dimmed2` and `dim` is between `dimmed1` and `dimmed2`, because the stock shades are too faint on the light background.
- **Light (Sun):** its sidebar and shade colors (`dark1`, `dark2`, `dimmed2`, `dimmed5`) are derived from the Light filter's offsets, as no public source lists them.

Contrast of text on the background is 12.5:1 to 14.7:1 across the filters.

## Rebuild

Every color lives in `scripts/generate.py`. Edit it, then:

```sh
python3 scripts/generate.py
```

It rewrites `themes/` and prints contrast ratios for each theme.

## Credits

- Monokai Pro and its filters are by [Monokai](https://monokai.pro) (Wimer Hazenberg). This port is not affiliated with or endorsed by Monokai. If you like these colors, [buy a Monokai Pro license](https://monokai.pro).
- Palette values follow the ports in [monokai-pro.nvim](https://github.com/loctvl842/monokai-pro.nvim) and [iTerm2-Color-Schemes](https://github.com/mbadolato/iTerm2-Color-Schemes).
- Inspired by [pedroparra/herdr-monokai](https://github.com/pedroparra/herdr-monokai), the classic Monokai for Herdr.

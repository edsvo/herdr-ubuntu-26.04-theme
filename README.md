# Ubuntu 26.04 Ptyxis palette for the Herdr app

This project provides color themes for the
[Herdr app](https://github.com/herdrdev/herdr-app) (the desktop app), not the
[Herdr TUI](https://herdr.dev/tui) (terminal user interface).

The themes match the Canonical Ubuntu 26.04 Ptyxis palette
([Ubuntu `ptyxis` source package][ptyxis-package], version 50.1-1ubuntu2,
Ubuntu 26.04 Resolute Raccoon).

[ptyxis-package]: https://launchpad.net/ubuntu/+source/ptyxis

Ptyxis is the default terminal app in Ubuntu 26.04. The Ubuntu build from
Canonical includes its own color palette, which differs from the upstream Ptyxis
palette. This project brings the Canonical palette to Herdr.

- **Two themes:** dark and light themes match the `[Dark]` and `[Light]`
  sections of the `Ubuntu.palette` file from Canonical.
- **Exact terminal colors:** each theme sets the background, foreground, cursor,
  and all 16 _American National Standards Institute_ (_ANSI_) terminal colors.
- **One-command install:** the `install.sh` script copies the themes into Herdr
  and configures them as the light and dark themes.

The following preview images show the dark and light themes:

![Preview of the Ubuntu 26.04 dark Herdr theme, showing ANSI color swatches,
interface token swatches, and a sample terminal line.](assets/preview-dark.svg)

![Preview of the Ubuntu 26.04 light Herdr theme, showing ANSI color swatches,
interface token swatches, and a sample terminal line.](assets/preview-light.svg)

## Get started

You need `bash` and Python 3 on Linux or macOS. Both are installed by default on
Ubuntu. On Windows, copy the two JSON files into your Herdr themes directory and
add the `theme` key to the `settings.json` file manually.

After you clone or download this repository, open a terminal in the repository
directory and then run:

```sh
./install.sh
```

If you downloaded a ZIP file and `./install.sh` isn't executable, run
`bash install.sh`.

The script does the following:

1. Copies both themes to the `~/.config/herdr-app/themes/` directory.
2. Adds the light and dark theme mapping to the
   `~/.config/herdr-app/settings.json` file without removing your other
   settings.
3. If Herdr is running, applies both themes immediately by running the
   `herdr-app do app.theme` command once for each theme.

You can run the script more than once. The script uses `HERDR_APP_HOME` if you
set it and accepts `--no-apply` to skip updating a running Herdr window.

After you install the themes, in Herdr, open **Settings**, select **Look**, and
then in the **Theme** section select **Ubuntu 26.04 Dark** or
**Ubuntu 26.04 Light**. If Herdr isn't running, it uses the themes on the next
launch.

## Manual install

To install the themes manually, follow these steps:

1. Open a terminal in the repository directory and then copy the theme files
   into the standard Herdr themes directory:

   ```sh
   mkdir -p ~/.config/herdr-app/themes
   cp themes/ubuntu-26.04-*.json ~/.config/herdr-app/themes/
   ```

2. Add the `theme` key to the JSON object in your
   `~/.config/herdr-app/settings.json` file and keep your other settings:

   ```json
   {
     "theme": {
       "light": "ubuntu-26.04-light",
       "dark": "ubuntu-26.04-dark"
     }
   }
   ```

3. If Herdr is running and the themes don't appear, apply both themes to the
   current layout:

   ```sh
   herdr-app do app.theme --name ubuntu-26.04-dark
   herdr-app do app.theme --name ubuntu-26.04-light
   ```

Herdr follows the system appearance setting automatically. Each `app.theme`
command sets only one theme, light or dark. Run both commands to apply both
themes.

A layout can set its own theme. A theme that you select in the Herdr theme
picker also overrides the theme set in the `settings.json` file for that
layout. When Herdr is running, the `install.sh` script sets both the light and
dark themes for the current layout. For other layouts, in **Settings** on the
**Look** page, select the Ubuntu themes, or update the theme setting for that
layout.

## Uninstall

To uninstall the themes, follow these steps:

1. Remove the theme files:

   ```sh
   rm -f ~/.config/herdr-app/themes/ubuntu-26.04-dark.json
   rm -f ~/.config/herdr-app/themes/ubuntu-26.04-light.json
   ```

2. Remove the `theme` key from the `~/.config/herdr-app/settings.json` file, or
   select another theme in Herdr.

## Common issues

- **The themes don't appear:** if you set `HERDR_APP_HOME`, confirm that the two
  JSON files are in the `$HERDR_APP_HOME/themes/` directory. Otherwise, confirm
  that they are in the `~/.config/herdr-app/themes/` directory. Then in Herdr,
  open **Settings**, select **Look**, and check the **Theme** section.
- **The theme files are installed, but the window doesn't change appearance:**
  the current layout might have its own theme. A saved choice in the theme
  picker can also override the theme set in the `settings.json` file. In
  **Settings** on the **Look** page, select an Ubuntu theme, or run both
  `app.theme` commands in the [Manual install](#manual-install) section.
- **Non-default Ubuntu accent color:** the themes use Ubuntu orange by default.
  For more information about changing the accent color, see
  [Accent colors](DESIGN.md#accent-colors).

## Theme files

The following table lists the theme files and their terminal colors:

| File | Matches | Background | Foreground and cursor |
| --- | --- | --- | --- |
| [`themes/ubuntu-26.04-dark.json`](themes/ubuntu-26.04-dark.json) | Canonical palette `[Dark]` | `#300A24` | `#FFFFFF` |
| [`themes/ubuntu-26.04-light.json`](themes/ubuntu-26.04-light.json) | Canonical palette `[Light]` | `#F8F8F8` | `#121212` |

All 16 ANSI colors in each theme file match those in the
`reference/Ubuntu.palette` file exactly.

## Palette source

The theme palette comes from the installed Canonical `ptyxis` package rather
than from upstream Ptyxis presets:

```sh
gresource extract /usr/bin/ptyxis /org/gnome/Ptyxis/palettes/Ubuntu.palette
```

The repository includes a copy in the
[`Ubuntu.palette` file](reference/Ubuntu.palette). This file contains the
Ubuntu-specific palette bundled by Canonical, not the upstream Ptyxis default
palette. The Ubuntu package changelog includes these 26.04 palette changes:

- Sets `UseSystemAccent=true` so menus use the system accent color.
- Adds a light variant (Launchpad bug #2122390).
- Changes the dark variant to increase contrast.

## Design notes

- Each theme file copies the terminal `background`, `foreground`, `cursor`, and
  ANSI 0-15 values verbatim from the matching `[Dark]` or `[Light]` section of
  the `Ubuntu.palette` file.
- Ptyxis doesn't specify a selection color, so the Herdr `selection` values are
  approximations chosen for contrast with the selected text.
- The Canonical palette uses `UseSystemAccent=true`. The Herdr `accent` and
  `ring` tokens use the default Ubuntu orange (`#E95420`), and
  `accent_foreground` uses white (`#FFFFFF`). White on `#E95420` has a contrast
  ratio of about 3.65:1, below 4.5:1 for normal-size text. For 4.5:1 contrast
  with `#E95420`, set `accent_foreground` to `#000000` (about 5.75:1). If you
  use a different system accent color, change `accent` and `ring`. Then check
  that `accent_foreground` has at least 4.5:1 contrast with the updated
  `accent`. Change `accent_foreground` if needed.
- Panel, surface, and status colors follow the palette and Yaru, the default
  Ubuntu theme.

For more information about the design choices and contrast notes, see
[Design choices and rationale](DESIGN.md).

## Optional: Match Ubuntu fonts

The themes set only colors, not fonts. On Ubuntu 26.04, the system monospace
font is Ubuntu Sans Mono, and the interface font is Ubuntu Sans. Herdr defaults
to JetBrains Mono and Geist.

To match the Ubuntu fonts, in Herdr, open **Settings** and select **Look**. In
the **Size and fonts** section, select Ubuntu Sans Mono for **Terminal font**
and Ubuntu Sans for **Interface font**.

Alternatively, add these font settings to the
`~/.config/herdr-app/settings.json` file:

```json
{
  "font": "Ubuntu Sans Mono",
  "ui_font": "Ubuntu Sans"
}
```

If you want to change only the terminal font, leave the interface font
unchanged. Both fonts come from the `fonts-ubuntu` package on Ubuntu 26.04.
The `install.sh` script and the theme files leave your fonts unchanged.

## Development

You don't need these checks to install or use the themes. These steps are for
local verification when you modify the theme files.

This project doesn't accept contributions.

### Validate the theme files

To validate both theme files against the reference palette, run:

```sh
./validate.py
```

The validator checks that both theme files are valid JSON files for Herdr
themes, contain 16 ANSI colors, use recognized color tokens, and match the
`reference/Ubuntu.palette` file. It also checks that duplicated base colors are
consistent.

To also verify the `reference/Ubuntu.palette` file against the locally installed
Canonical `ptyxis` package, run:

```sh
./validate.py --check-installed
```

### Regenerate previews

To regenerate the theme previews from the theme files, run:

```sh
./scripts/render-previews.py
```

## Credits and license

Original project code, theme files, documentation, and generated previews are
licensed under the [MIT License](LICENSE).

The [`Ubuntu.palette` file](reference/Ubuntu.palette) comes unchanged from the
Ubuntu `ptyxis` package (upstream
[Ptyxis](https://gitlab.gnome.org/chergert/ptyxis), Copyright (C) 2017-2024
Christian Hergert) and is licensed under GPL-3.0-or-later. That file isn't
covered by the MIT License. The GPL-3.0 license text is in the
[GPL-3.0 license file](reference/LICENSE). For more information about
third-party attribution, see the [`NOTICE` file](NOTICE).

- The Ubuntu 26.04 palette changes come from the Canonical `ptyxis` package.
- The Herdr theme format and token conventions come from the Herdr app.

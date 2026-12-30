# Design choices and rationale

This document explains the design decisions for the Herdr color tokens that the
Canonical Ubuntu 26.04 Ptyxis palette doesn't provide. Ptyxis is the default
terminal app in Ubuntu 26.04. The `themes/ubuntu-26.04-dark.json` and
`themes/ubuntu-26.04-light.json` files reproduce the terminal palette exactly.

## Two theme files

A Herdr theme file describes one appearance. The two files correspond to the
`[Dark]` and `[Light]` sections of the `Ubuntu.palette` file from Canonical, and
the `settings.json` file selects between the dark and light themes:

```json
{ "theme": { "light": "ubuntu-26.04-light", "dark": "ubuntu-26.04-dark" } }
```

This setup lets Herdr switch to match the system light or dark setting without
changing the terminal's Ubuntu palette.

## Terminal and text colors

- The themes take the `background`, `foreground`, `cursor`, and `ansi[0..15]`
  values directly from the matching `[Dark]` or `[Light]` section of the
  `Ubuntu.palette` file.
- The themes set `terminal_foreground` to the same value as the palette's
  `Foreground` field: `#FFFFFF` in the dark theme and `#121212` in the light
  theme. As a result, the default terminal text matches Ptyxis exactly.
- The user interface `foreground` token also uses the palette foreground. In
  the dark theme, the value is `#FFFFFF`. In the light theme, the value is
  `#121212`.

## Selection colors

The Ptyxis palette format doesn't include a selection key, and the Virtual
Terminal Emulator uses its own highlight color. Herdr requires a `selection`
color, so the themes use the following values:

- The dark theme uses `#5E3450`, a lighter aubergine color with a contrast ratio
  of about 10:1 against white selected text.
- The light theme uses `#D6C9D1`, a slightly purple-tinted light neutral color
  with a contrast ratio of about 11.7:1 against `#121212` selected text.

These colors are approximations. Ptyxis doesn't provide selection color values.

## Accent colors

The Canonical palette sets `UseSystemAccent=true`. On Ubuntu 26.04, the default
system accent color is orange, and Yaru, the default Ubuntu theme, defines
`@define-color accent_color #E95420` with `theme_selected_fg_color #FFFFFF`.
Both Herdr themes use the following values:

- `accent`: `#E95420`
- `accent_foreground`: `#FFFFFF`
- `ring`: `#E95420`

White on `#E95420` has a contrast ratio of about 3.65:1, below 4.5:1 for
normal-size text. For 4.5:1 contrast with `#E95420`, set `accent_foreground` to
`#000000` (about 5.75:1).

Herdr theme files are static. If you select a different Ubuntu accent color,
such as purple or blue in Ubuntu **Settings**, update `accent` and `ring` in
both theme files to match. Check that `accent_foreground` has at least 4.5:1
contrast with the updated `accent`, and update `accent_foreground` if needed.

## Dark panel colors

The dark interface uses the aubergine terminal background as its base. The
following table lists the dark panel tokens and their rationale:

| Token | Value | Rationale |
| --- | --- | --- |
| `background`, `surface` | `#300A24` | Exact dark terminal background. |
| `chrome` | `#1C0515` | Darker aubergine for sidebars, bars, and the area around cards. It creates contrast without a neutral-gray frame. |
| `canvas` | `#23071A` | Middle layer between `chrome` and `background`, following the Herdr layered-surface model. |
| `popover` | `#3F102F` | Lighter raised layer for menus and dialogs. |
| `raised` | `#481334` | Next lighter control or row layer for inputs, buttons, and hovered actions. |
| `hover` | `#ffffff14` | Translucent white (about 8%) so hover states blend over `chrome`, cards, and popovers. |
| `selected` | `#ffffff24` | Translucent white (about 14%), higher opacity than `hover`, to mark active rows and tabs. |
| `border` | `#ffffff1f` | Translucent divider or border (about 12%). |
| `input` | `#ffffff30` | Higher-opacity translucent border for inputs (about 19%). |
| `muted` | `#CDB8C6` | Rose-tinted gray in the aubergine family, at about 9.4:1 on `#300A24`. |
| `dim` | `#9B7F90` | Darker rose-tinted gray for secondary labels, at about 4.9:1 on `#300A24`. |
| `solid` | `#FFFFFF` | Background for a primary button, following the Herdr light-on-dark convention. |
| `solid_foreground` | `#300A24` | Text color for a primary button, matching the theme background. |

## Light panel colors

The light interface follows the Yaru light hierarchy and uses the exact light
terminal background. The following table lists the light panel tokens and their
rationale:

| Token | Value | Rationale |
| --- | --- | --- |
| `background` | `#F8F8F8` | Exact light terminal background. |
| `surface` | `#FFFFFF` | White card and panel surface, matching the Yaru light base color. |
| `canvas` | `#EFEFEF` | Darker layer behind cards. |
| `chrome` | `#E9E9E9` | Light gray frame for sidebars and bars, close to the Yaru light frame color. |
| `popover` | `#FFFFFF` | Menus and dialogs use the lightest surface color (`#FFFFFF`). |
| `raised` | `#F0F0F0` | Light gray surface for raised controls and rows. |
| `hover` | `#0000000d` | Translucent black (about 5%) for hover states on light surfaces. |
| `selected` | `#00000014` | Translucent black (about 8%) for selected rows and tabs. |
| `border` | `#0000001f` | Translucent border (about 12%). |
| `input` | `#00000033` | Higher-opacity translucent input border (about 20%). |
| `muted` | `#5F5F5F` | Close to the Yaru light unfocused foreground (`#636363`), at about 6:1 on `#F8F8F8`. |
| `dim` | `#8A8A8A` | Lower-emphasis secondary gray, at about 3.25:1 on `#F8F8F8` (below 4.5:1 for normal-size text). |
| `solid` | `#121212` | Background for a primary button, following the Herdr dark-on-light convention. |
| `solid_foreground` | `#F8F8F8` | Text color for a primary button, matching the theme background. |

## Status colors

The themes map status colors to semantic colors in the Ubuntu palette. The
light theme uses darker palette variants where the brighter dark-theme variants
have lower contrast on `#F8F8F8`. The following table lists the status colors
and their palette sources:

| Status | Dark | Light | Palette source |
| --- | --- | --- | --- |
| `working` | `#FCE94F` | `#80721B` | Yellow: the dark theme uses `Color11`. The light theme uses the darker `Color11` for contrast. |
| `blocked` | `#F93632` | `#CE191C` | Red: both themes use `Color9`. |
| `done` | `#8AE234` | `#3F7E04` | Green: the dark theme uses `Color10`. The light theme uses `Color2` for contrast. |
| `idle`, `unknown` | `#9B7F90` | `#707070` | The dark theme uses the theme's `dim` color. The light theme uses `Color8` from the palette. |

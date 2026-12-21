<div align="center">

<img src="assets/space-explorer-banner.png" alt="Space Explorer — Omarchy 4.6+ Community Theme Banner" width="100%" />

# Space Explorer for Omarchy

**A dark, atmospheric Deep Cosmic Void & Cherenkov Cyan theme for Omarchy 4.6+, Arch Linux & Hyprland**

[![Omarchy 4.6+](https://img.shields.io/badge/Omarchy-4.6%2B-4cc9f0?style=for-the-badge&labelColor=0b0e14)](https://omarchy.org/)
[![Arch Linux](https://img.shields.io/badge/Arch%20Linux-blue?style=for-the-badge&logo=archlinux&logoColor=4cc9f0&color=1e3a5f&labelColor=0b0e14)](https://archlinux.org/)
[![Hyprland](https://img.shields.io/badge/Hyprland-Wayland-3a86ff?style=for-the-badge&labelColor=0b0e14)](https://hyprland.org/)
[![Strata](https://img.shields.io/badge/Strata%20%26%20Flea-Quattro%20Sync-2ec4b6?style=for-the-badge&labelColor=0b0e14)](#what-is-themed)
[![License: MIT](https://img.shields.io/badge/Config%20License-MIT-9b5de5?style=for-the-badge&labelColor=0b0e14)](LICENSE)

<br />

### Quick One-Line Install (Omarchy 4.6+)

```bash
omarchy-theme-install https://github.com/techaeris/omarchy-theme-space-explorer
```

</div>

---

## Overview

**Space Explorer** brings the deep cosmic void, Cherenkov radiation glow, and machined starship observatory instrumentation of **Dogan Ural's** *Latent Space Explorer* panoramic series to **Omarchy 4.6+**. Every color in [`colors.toml`](colors.toml) is validated to WCAG AA/AAA contrast standards via `omarchy agent look theme`—anchoring the desktop in Deep Cosmic Void (`#0b0e14`), machined Hull Slate (`#141923`), Starlight Silver (`#e2e8f0`), Cherenkov Cyan (`#4cc9f0`), Orbital Indigo selections (`#1e3a5f`), Ion Teal (`#2ec4b6`), Solar Amber (`#f77f00`), Starlight Cobalt (`#3a86ff`), Nebula Violet (`#9b5de5`), and Event-Horizon Crimson (`#e63946`).

Built natively on Omarchy 4.6's `colors.toml` template engine—shipping **zero `.lua` or terminal config overrides**—so both `omarchy-theme-install` and `./install.sh` apply cleanly without dropped files.

### What Is Themed

- **Omarchy 4.6 Native Palette ([`colors.toml`](colors.toml)):** Drives Hyprland `45deg` active border gradients (`Cherenkov Cyan → Starlight Cobalt → Nebula Violet`), inactive borders, **Ghostty**, **Alacritty**, **Foot**, **Kitty**, **Neovim**, **Helix**, **VS Code**, **Qt**, **Obsidian**, **fcitx5**, and RGB keyboard backlighting directly via Omarchy's template system.
- **Omarchy 4.6 Shell ([`shell.toml`](shell.toml)):** Skins the top bar, app launcher, Omarchy menu, notifications, OSD, polkit dialogs, carousel background switcher, and lockscreen with Deep Cosmic Void surfaces, Hull Silver borders, Orbital Indigo selections, and Cherenkov Cyan focus rings.
- **System Monitors, Browsers & Icons ([`btop.theme`](btop.theme), [`chromium.theme`](chromium.theme), [`icons.theme`](icons.theme)):** Dedicated Deep Cosmic Void & Cherenkov Cyan telemetry graphs for `btop`, matching Chromium/Helium browser chrome (`11,14,20`), and `Yaru-blue` icon tinting.
- **GTK 3 & GTK 4 ([`gtk.css`](gtk.css) + optional sync hook):** Cohesive Deep Cosmic Void backgrounds, raised Hull Slate cards, Orbital Indigo selections, and Cherenkov Cyan accents across GTK dialogs and applications.
- **File Managers (Strata & Flea):** Live **Omarchy Quattro** theme sync out of the box for both **Strata** and **Flea**, plus a standalone [`strata.toml`](strata.toml) custom palette for Strata's theme library.
- **2 Optional Lockscreen Explorer Presets ([`lock-designs/SpaceExplorerHUD.qml`](lock-designs/SpaceExplorerHUD.qml) & [`lock-designs/SpaceExplorerEditorial.qml`](lock-designs/SpaceExplorerEditorial.qml)):** A **Centered Orbital HUD** tailored for the 4-pane Observatory Viewports and an **Asymmetric Bottom-Left Telemetry** layout crafted for the 14 Featured Hero Cards.
- **Optional Extras ([`cursors/Space-Explorer-Cyan/`](cursors/Space-Explorer-Cyan/) & [`fastfetch/`](fastfetch/)):** Dual multi-size XCursor (`24`, `32`, `48` px) + native SVG Hyprcursor (`*.hlc`) pack with an 8-frame rotating orbital telemetry ring spinner, plus a custom **Orbital Astrolabe** Fastfetch layout.

---

## Desktop Screenshots

<div align="center">
  <img src="preview.png" alt="Space Explorer Desktop Showcase — Observatory Viewport, Fastfetch & Btop" width="100%" />
  <br />
  <em>Live Omarchy 4.6 desktop featuring the Sector 01 4-Pane Observatory Viewport, Orbital Astrolabe Fastfetch, and Space Explorer btop with Cherenkov Cyan → Nebula Violet borders</em>
</div>

<br />

<div align="center">
  <img src="assets/fastfetch-showcase.webp" alt="Ghostty + Fastfetch Orbital Astrolabe Showcase" width="88%" />
  <br />
  <em>Ghostty + Fastfetch showcasing the Orbital Astrolabe ASCII emblem and Deep Cosmic Void palette</em>
</div>

<br />

| Optional Lockscreen — Centered Orbital HUD (`SpaceExplorerHUD.qml`) | Optional Lockscreen — Asymmetric Telemetry (`SpaceExplorerEditorial.qml`) |
| :---: | :---: |
| ![Space Explorer HUD Lockscreen](assets/lockscreen-hud-preview.webp) | ![Space Explorer Editorial Lockscreen](assets/lockscreen-editorial-preview.webp) |

<div align="center">
  <em>Two optional <a href="#optional-lockscreens-lockscreen-explorer">Lockscreen Explorer presets</a>: Centered Orbital HUD over the Sector 01 Observatory Viewport &amp; Asymmetric Bottom-Left Telemetry over Panel 08 (Galactic Vortex)</em>
</div>

### Wallpaper Previews

| Sector 01 — 4-Pane Observatory Viewport | Sector 04 — 4-Pane Observatory Viewport |
| :---: | :---: |
| [![Sector 01 Observatory Viewport](assets/preview-viewport-01.webp)](backgrounds/space_explorer_viewport_01.png) | [![Sector 04 Observatory Viewport](assets/preview-viewport-04.webp)](backgrounds/space_explorer_viewport_04.png) |

| Sector 02 — Seamless Borderless Panorama | Sector 05 — Seamless Borderless Panorama |
| :---: | :---: |
| [![Sector 02 Seamless Panorama](assets/preview-panorama-02.webp)](backgrounds/space_explorer_panorama_02.png) | [![Sector 05 Seamless Panorama](assets/preview-panorama-05.webp)](backgrounds/space_explorer_panorama_05.png) |

| Panel 01 — Orbital Colonnade (Artwork Left) | Panel 08 — Galactic Vortex (Artwork Right) |
| :---: | :---: |
| [![Panel 01 Orbital Colonnade](assets/preview-panel-01.webp)](backgrounds/space_explorer_panel_01.png) | [![Panel 08 Galactic Vortex](assets/preview-panel-08.webp)](backgrounds/space_explorer_panel_08.png) |

---

## Color Palette

| Role | Name | Hex | Swatch |
| :--- | :--- | :---: | :---: |
| **Background / `color0`** | Deep Cosmic Void | `#0b0e14` | ![#0b0e14](https://img.shields.io/badge/%20-0b0e14?style=flat-square&color=0b0e14) |
| **Dark Surface** | Deep Hull Void | `#10151f` | ![#10151f](https://img.shields.io/badge/%20-10151f?style=flat-square&color=10151f) |
| **Surface / Cards** | Hull Slate | `#141923` | ![#141923](https://img.shields.io/badge/%20-141923?style=flat-square&color=141923) |
| **Bright Black / `color8`** | Dark Hull Slate | `#1e293b` | ![#1e293b](https://img.shields.io/badge/%20-1e293b?style=flat-square&color=1e293b) |
| **Selection** | Orbital Indigo | `#1e3a5f` | ![#1e3a5f](https://img.shields.io/badge/%20-1e3a5f?style=flat-square&color=1e3a5f) |
| **Muted / Comments** | Telemetry Slate | `#64748b` | ![#64748b](https://img.shields.io/badge/%20-64748b?style=flat-square&color=64748b) |
| **Light Text / `color7`** | Hull Silver | `#cbd5e1` | ![#cbd5e1](https://img.shields.io/badge/%20-cbd5e1?style=flat-square&color=cbd5e1) |
| **Primary Foreground** | Starlight Silver | `#e2e8f0` | ![#e2e8f0](https://img.shields.io/badge/%20-e2e8f0?style=flat-square&color=e2e8f0) |
| **Bright White / `color15`** | Zenith White | `#f8fafc` | ![#f8fafc](https://img.shields.io/badge/%20-f8fafc?style=flat-square&color=f8fafc) |
| **Accent / Cursor / `color6`** | Cherenkov Cyan | `#4cc9f0` | ![#4cc9f0](https://img.shields.io/badge/%20-4cc9f0?style=flat-square&color=4cc9f0) |
| **Bright Cyan / `color14`** | Bright Aurora | `#72efdd` | ![#72efdd](https://img.shields.io/badge/%20-72efdd?style=flat-square&color=72efdd) |
| **Red / `color1`** | Event-Horizon Crimson | `#e63946` | ![#e63946](https://img.shields.io/badge/%20-e63946?style=flat-square&color=e63946) |
| **Bright Red / `color9`** | Bright Crimson | `#ff5a67` | ![#ff5a67](https://img.shields.io/badge/%20-ff5a67?style=flat-square&color=ff5a67) |
| **Green / `color2`** | Ion Teal | `#2ec4b6` | ![#2ec4b6](https://img.shields.io/badge/%20-2ec4b6?style=flat-square&color=2ec4b6) |
| **Bright Green / `color10`** | Bright Ion Cyan | `#48cae4` | ![#48cae4](https://img.shields.io/badge/%20-48cae4?style=flat-square&color=48cae4) |
| **Yellow / `color3`** | Solar Amber | `#f77f00` | ![#f77f00](https://img.shields.io/badge/%20-f77f00?style=flat-square&color=f77f00) |
| **Bright Yellow / `color11`** | Bright Solar Gold | `#ffbe0b` | ![#ffbe0b](https://img.shields.io/badge/%20-ffbe0b?style=flat-square&color=ffbe0b) |
| **Blue / `color4`** | Starlight Cobalt | `#3a86ff` | ![#3a86ff](https://img.shields.io/badge/%20-3a86ff?style=flat-square&color=3a86ff) |
| **Bright Blue / `color12`** | Bright Cobalt | `#60a5fa` | ![#60a5fa](https://img.shields.io/badge/%20-60a5fa?style=flat-square&color=60a5fa) |
| **Magenta / `color5`** | Nebula Violet | `#9b5de5` | ![#9b5de5](https://img.shields.io/badge/%20-9b5de5?style=flat-square&color=9b5de5) |
| **Bright Magenta / `color13`** | Bright Nebula | `#c084fc` | ![#c084fc](https://img.shields.io/badge/%20-c084fc?style=flat-square&color=c084fc) |

---

## Wallpaper Collection (`28 × 2880×1800` @ `400 DPI`, 0% Cropped)

Every master wallpaper in [`backgrounds/`](backgrounds/) is rendered at exact `2880×1800` (16:10) with `400 DPI` metadata and **0% cropping** of Dogan Ural's panoramic source panels, complete with understated telemetry captions, `Inspired by artwork from Dogan Ural`, and `built by TECHAERIS` signatures.

### 7 × 4-Pane Observatory Viewports
Each viewport mounts all four sequential panoramic slices (`1 → 2 → 3 → 4`) inside a machined Deep Cosmic Void (`#0b0e14`) & Hull Slate (`#141923`) starship observation bezel separated by `18px` dark metallic mullions with subtle `1px` Cherenkov Cyan (`#4cc9f0`) and Starlight Silver inner bevel highlights:

| File | Sector | Designation |
| :--- | :---: | :--- |
| [`space_explorer_viewport_01.png`](backgrounds/space_explorer_viewport_01.png) | `SECTOR 01` | **Orbital Colonnade** |
| [`space_explorer_viewport_02.png`](backgrounds/space_explorer_viewport_02.png) | `SECTOR 02` | **Singularity Vortex** |
| [`space_explorer_viewport_03.png`](backgrounds/space_explorer_viewport_03.png) | `SECTOR 03` | **Wormhole Horizon** |
| [`space_explorer_viewport_04.png`](backgrounds/space_explorer_viewport_04.png) | `SECTOR 04` | **Galactic Spiral** |
| [`space_explorer_viewport_05.png`](backgrounds/space_explorer_viewport_05.png) | `SECTOR 05` | **Relativistic Stream** |
| [`space_explorer_viewport_06.png`](backgrounds/space_explorer_viewport_06.png) | `SECTOR 06` | **Accretion Funnel** |
| [`space_explorer_viewport_07.png`](backgrounds/space_explorer_viewport_07.png) | `SECTOR 07` | **Singularity Beacon** |

### 7 × Seamless Borderless Panoramas
Edge-to-edge stitched panoramas (`1 + 2 + 3 + 4`, zero internal dividers) scaled uncropped inside an outer dark-space telemetry frame:

| File | Sector | Designation |
| :--- | :---: | :--- |
| [`space_explorer_panorama_01.png`](backgrounds/space_explorer_panorama_01.png) | `SECTOR 01` | **Orbital Colonnade** |
| [`space_explorer_panorama_02.png`](backgrounds/space_explorer_panorama_02.png) | `SECTOR 02` | **Singularity Vortex** |
| [`space_explorer_panorama_03.png`](backgrounds/space_explorer_panorama_03.png) | `SECTOR 03` | **Wormhole Horizon** |
| [`space_explorer_panorama_04.png`](backgrounds/space_explorer_panorama_04.png) | `SECTOR 04` | **Galactic Spiral** |
| [`space_explorer_panorama_05.png`](backgrounds/space_explorer_panorama_05.png) | `SECTOR 05` | **Relativistic Stream** |
| [`space_explorer_panorama_06.png`](backgrounds/space_explorer_panorama_06.png) | `SECTOR 06` | **Accretion Funnel** |
| [`space_explorer_panorama_07.png`](backgrounds/space_explorer_panorama_07.png) | `SECTOR 07` | **Singularity Beacon** |

### 14 × Asymmetric Featured Hero Cards
Two curated vertical slices per sector rendered uncropped in a Cherenkov Cyan (`#4cc9f0`) & Hull Silver (`#94a3b8`) corner-bracket telemetry frame, alternating **Artwork Left / Typography Right** (odd) and **Artwork Right / Typography Left** (even):

| File | Sector / Panel | Plate Title | Layout |
| :--- | :---: | :--- | :--- |
| [`space_explorer_panel_01.png`](backgrounds/space_explorer_panel_01.png) | `SECTOR 01 // PANEL 02` | **Orbital Colonnade** | Artwork Left · Typography Right |
| [`space_explorer_panel_02.png`](backgrounds/space_explorer_panel_02.png) | `SECTOR 01 // PANEL 01` | **Ring Ascension** | Artwork Right · Typography Left |
| [`space_explorer_panel_03.png`](backgrounds/space_explorer_panel_03.png) | `SECTOR 02 // PANEL 01` | **Event Horizon** | Artwork Left · Typography Right |
| [`space_explorer_panel_04.png`](backgrounds/space_explorer_panel_04.png) | `SECTOR 02 // PANEL 03` | **Gravity Well** | Artwork Right · Typography Left |
| [`space_explorer_panel_05.png`](backgrounds/space_explorer_panel_05.png) | `SECTOR 03 // PANEL 01` | **Accretion Plane** | Artwork Left · Typography Right |
| [`space_explorer_panel_06.png`](backgrounds/space_explorer_panel_06.png) | `SECTOR 03 // PANEL 03` | **Wormhole Arc** | Artwork Right · Typography Left |
| [`space_explorer_panel_07.png`](backgrounds/space_explorer_panel_07.png) | `SECTOR 04 // PANEL 01` | **Alpine Observatory** | Artwork Left · Typography Right |
| [`space_explorer_panel_08.png`](backgrounds/space_explorer_panel_08.png) | `SECTOR 04 // PANEL 02` | **Galactic Vortex** | Artwork Right · Typography Left |
| [`space_explorer_panel_09.png`](backgrounds/space_explorer_panel_09.png) | `SECTOR 05 // PANEL 02` | **Photon Crest** | Artwork Left · Typography Right |
| [`space_explorer_panel_10.png`](backgrounds/space_explorer_panel_10.png) | `SECTOR 05 // PANEL 03` | **Plasma River** | Artwork Right · Typography Left |
| [`space_explorer_panel_11.png`](backgrounds/space_explorer_panel_11.png) | `SECTOR 06 // PANEL 01` | **Starlight Cascade** | Artwork Left · Typography Right |
| [`space_explorer_panel_12.png`](backgrounds/space_explorer_panel_12.png) | `SECTOR 06 // PANEL 04` | **Orbital Crest** | Artwork Right · Typography Left |
| [`space_explorer_panel_13.png`](backgrounds/space_explorer_panel_13.png) | `SECTOR 07 // PANEL 02` | **Warp Corridor** | Artwork Left · Typography Right |
| [`space_explorer_panel_14.png`](backgrounds/space_explorer_panel_14.png) | `SECTOR 07 // PANEL 03` | **Singularity Beacon** | Artwork Right · Typography Left |

---

## Multi-Monitor & Ultrawide Auto-Adaptation

All 28 source wallpapers are mastered at `2880×1800` (16:10) with pure Deep Cosmic Void (`#0b0e14`) outer margins so 16:10 displays render natively with zero modification. When paired with external **16:9**, **21:9**, **32:9** ultrawide, or rotated portrait displays, [`scripts/adapt-wallpapers.sh`](scripts/adapt-wallpapers.sh) automatically extends the cosmic frame without cropping or stretching:

- **Dynamic Output Detection:** Queries every active output via `hyprctl monitors -j` (accounting for resolution and rotation `transform`)—no hardcoded display names required.
- **Native Displays Untouched:** Any monitor matching the wallpaper's native aspect ratio keeps the original file directly.
- **Seamless Borderless Edge Blending:** Generates and caches exact target-resolution canvases in `~/.cache/omarchy-bg-adapted/` extending the outer `#0b0e14` edges smoothly with zero seams.
- **Daemon & Hotplug Support:** Integrates with Omarchy 4.6+ (`omarchy-shell`), `swww`, `hyprpaper`, and `swaybg`, wired into Omarchy theme/wallpaper hooks (`hooks/theme-set` and `hooks/bg-next`) by `./install.sh`:

```bash
# Adapt once for currently connected displays
omarchy-adapt-wallpapers

# Watch Hyprland IPC (.socket2.sock) for monitor hotplug events
omarchy-adapt-wallpapers --watch
```

*(Requires `hyprctl`, `jq`, and ImageMagick `magick`; optional `socat` or `python3` for `--watch`.)*

---

## Optional Lockscreens (Lockscreen Explorer)

Two optional custom lockscreen presets for Omarchy's **Lockscreen Explorer** plugin (`io.github.sirjul1337.lock-explorer`) are bundled in [`lock-designs/`](lock-designs/):

| Variant | File | Lockscreen Explorer ID | Best Paired With |
| :--- | :--- | :--- | :--- |
| **Space Explorer HUD** *(Centered Orbital HUD)* | [`lock-designs/SpaceExplorerHUD.qml`](lock-designs/SpaceExplorerHUD.qml) | `my-spaceexplorerhud` | 4-Pane Observatory Viewports & Seamless Panoramas |
| **Space Explorer Editorial** *(Asymmetric Bottom-Left Telemetry)* | [`lock-designs/SpaceExplorerEditorial.qml`](lock-designs/SpaceExplorerEditorial.qml) | `my-spaceexplorereditorial` | 14 Asymmetric Featured Hero Cards |

### Installing the Optional Lockscreens

```bash
# 1. Copy one or both presets into Lockscreen Explorer's custom designs directory
mkdir -p ~/.config/omarchy/lock-designs
cp lock-designs/SpaceExplorerHUD.qml lock-designs/SpaceExplorerEditorial.qml ~/.config/omarchy/lock-designs/

# 2. Rescan custom designs in Lockscreen Explorer
omarchy-shell lock rescanDesigns

# 3. Activate your preferred variant
omarchy-shell lock setDesign my-spaceexplorerhud         # Centered Orbital HUD
omarchy-shell lock setDesign my-spaceexplorereditorial   # Asymmetric Bottom-Left Telemetry

# Optional: preview either variant without locking (press Esc to close)
omarchy-shell lock previewDesign my-spaceexplorerhud
omarchy-shell lock previewDesign my-spaceexplorereditorial
```

---

## Extras

### Space-Explorer-Cyan Cursor Pack (XCursor + Hyprcursor)

A custom aerospace vector cursor set in [`cursors/Space-Explorer-Cyan/`](cursors/Space-Explorer-Cyan/) forged in Deep Cosmic Void (`#0b0e14`), Cherenkov Cyan (`#4cc9f0`), Zenith White highlights (`#f8fafc`), and Event-Horizon Crimson (`#e63946`) forbidden pointers. Ships with both **multi-size XCursor binaries** (`24`, `32`, `48` px + `index.theme`) for GTK/Qt/XWayland apps and **native SVG Hyprcursors** (`hyprcursors/*.hlc` + `manifest.hl`) for crisp HiDPI scaling on Hyprland, including an **8-frame rotating orbital telemetry ring** spinner for `wait` and `progress`.

<div align="center">
  <img src="assets/cursor-preview.webp" alt="Space-Explorer-Cyan XCursor and Hyprcursor Theme Preview" width="100%" />
</div>

```bash
# 1. Install into your user icon/cursor directory
mkdir -p ~/.local/share/icons
cp -r cursors/Space-Explorer-Cyan ~/.local/share/icons/

# 2. Apply immediately in Hyprland
hyprctl setcursor Space-Explorer-Cyan 24

# 3. Persist across sessions in Omarchy 4.6+ (~/.config/hypr/envs.lua):
#      hl.env("XCURSOR_THEME", "Space-Explorer-Cyan")
#      hl.env("HYPRCURSOR_THEME", "Space-Explorer-Cyan")
```

### Space Explorer Fastfetch Layout (Orbital Astrolabe)

A custom Deep Cosmic Void & Cherenkov Cyan Fastfetch layout in [`fastfetch/`](fastfetch/) pairing a stylized **Orbital Astrolabe / Celestial Horizon** ASCII emblem ([`fastfetch/orbital-astrolabe.txt`](fastfetch/orbital-astrolabe.txt)) with a matching Space Explorer system summary ([`fastfetch/config.jsonc`](fastfetch/config.jsonc)) labeled **`Space Explorer for Omarchy • techaeris`**.

```bash
# Install the Space Explorer Fastfetch config & ASCII art
mkdir -p ~/.config/fastfetch
cp fastfetch/config.jsonc fastfetch/orbital-astrolabe.txt ~/.config/fastfetch/

# Run Fastfetch
fastfetch

# Optional: also use the Orbital Astrolabe as your Omarchy About logo
omarchy branding about ~/.config/fastfetch/orbital-astrolabe.txt
```

### Custom ASCII Screensaver

A custom Deep Cosmic Void & Cherenkov Cyan UTF-8 block-art screensaver in [`screensaver/space-explorer.txt`](screensaver/space-explorer.txt) featuring a ringed planet, orbital spacecraft trajectory, and **`SPACE EXPLORER`** block typography sized cleanly for Omarchy 4.6+'s native screensaver without wrapping.

<div align="center">
  <img src="assets/screensaver-preview.webp" alt="Space Explorer — Deep Cosmic Void & Cherenkov Cyan Custom ASCII Screensaver Preview" width="100%" />
</div>

```bash
mkdir -p ~/.config/omarchy/branding
cp screensaver/space-explorer.txt ~/.config/omarchy/branding/screensaver.txt
omarchy launch screensaver force
```

### Discord / Vencord Theme

A self-contained [`vencord.theme.css`](vencord.theme.css) theme file (compatible with **Vencord**, **Vesktop**, and **BetterDiscord**, with zero external `@import` dependencies) is included at the repository root to bring **Space Explorer**'s Deep Cosmic Void and Cherenkov Cyan palette to Discord.

1. Drop [`vencord.theme.css`](vencord.theme.css) into your Discord client's `themes/` folder (for example `~/.config/vesktop/themes/`, `~/.config/Vencord/themes/`, or `~/.config/BetterDiscord/themes/`):
   ```bash
   # Example for Vesktop (adjust path for Vencord or BetterDiscord)
   mkdir -p ~/.config/vesktop/themes
   cp vencord.theme.css ~/.config/vesktop/themes/space-explorer.theme.css
   ```
2. Open Discord/Vesktop → **Settings → Themes** (or **Vencord → Themes**) and enable **Space Explorer**.

---

## Installation

### Option 1: Native Omarchy 4.6+ One-Line Install

```bash
omarchy-theme-install https://github.com/techaeris/omarchy-theme-space-explorer
```

*(Because this theme uses Omarchy 4.6's native `colors.toml` template engine with zero `.lua` or terminal overrides, `omarchy-theme-install` installs the complete palette, shell styling, `btop.theme`, `chromium.theme`, `icons.theme`, and all 28 wallpapers cleanly out of the box.)*

### Option 2: Full Installer Script (Adds Multi-Monitor Auto-Adaptation Hooks, GTK 3/4 Sync & Strata Palette)

```bash
git clone https://github.com/techaeris/omarchy-theme-space-explorer.git
cd omarchy-theme-space-explorer
./install.sh
omarchy-theme-set space-explorer
```

### Cycling Wallpapers

- Press **`Super + Ctrl + Space`** to open Omarchy's visual background carousel switcher.
- Run **`omarchy theme bg next`** to cycle through all 28 high-DPI wallpapers.

### Using Tern?

This theme works automatically with **[Omarchy for Tern](https://github.com/acrogenesis/tern-omarchy)** by [@acrogenesis](https://github.com/acrogenesis). Install the plugin once inside Tern and it will sync your tabs, sidebar, cursor, selection, and all 16 ANSI colors live whenever you switch Omarchy themes:

```bash
tern plugin install github.com/acrogenesis/tern-omarchy
```

---

## Artwork Attribution & Credits

- **Latent Space Explorer Panoramic Series (28 Wallpapers):** All 7 panoramic 4-panel sets featured across the 4-Pane Observatory Viewports (`space_explorer_viewport_01–07.png`), Seamless Borderless Panoramas (`space_explorer_panorama_01–07.png`), and Asymmetric Featured Hero Cards (`space_explorer_panel_01–14.png`) are inspired by and showcase the original *Latent Space Explorer* artwork of **Dogan Ural** ([`@doganuraldesign`](https://x.com/doganuraldesign)). Every wallpaper was framed at `2880×1800` (`400 DPI`) with 0% cropping so 100% of the artwork remains intact. Please follow and support Dogan Ural's incredible work on X: **[https://x.com/doganuraldesign](https://x.com/doganuraldesign)**
- **Theme Engineering, Observatory Framing & Extras (`built by TECHAERIS`):** All theme configuration files, color palette definitions, wallpaper observatory bezels/telemetry typography, multi-monitor adaptation scripts & hooks, Lockscreen Explorer QML designs, `Space-Explorer-Cyan` cursors, Fastfetch Orbital Astrolabe art, and repository branding (`assets/space-explorer-banner.png` & `assets/space-explorer-crest.png`) were crafted by **Techaeris (Alex Hernandez)**.

---

## License

- **Theme & Bundled Assets ([MIT License](LICENSE)):** All theme configuration files, color palette definitions, TOML/CSS stylesheets, hooks, scripts, Lockscreen Explorer QML layouts (`lock-designs/`), `Space-Explorer-Cyan` cursors (`cursors/Space-Explorer-Cyan/`), and `fastfetch` art (`fastfetch/`) are released under the **MIT License** ([`LICENSE`](LICENSE)).
- **Wallpaper Attribution:** Wallpaper compositions featuring or inspired by the *Latent Space Explorer* illustrations of **Dogan Ural** ([`@doganuraldesign`](https://x.com/doganuraldesign)) are included for personal desktop customization with full artist credit alongside `built by TECHAERIS`. All rights to the original *Latent Space Explorer* illustrations belong exclusively to **Dogan Ural**.

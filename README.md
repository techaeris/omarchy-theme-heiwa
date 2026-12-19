<div align="center">

<img src="assets/heiwa-banner.png" alt="HEIWA (平和) — Japanese Serenity Theme for Omarchy 4.6+ Banner" width="100%" />

# HEIWA (平和) for Omarchy

**A warm, contemplative Kyoto Midnight & Andon Lantern Amber Japanese Serenity theme for Omarchy 4.6+, Arch Linux & Hyprland**

[![Omarchy 4.6+](https://img.shields.io/badge/Omarchy-4.6%2B-e8924b?style=for-the-badge&labelColor=12131a)](https://omarchy.org/)
[![Arch Linux](https://img.shields.io/badge/Arch%20Linux-blue?style=for-the-badge&logo=archlinux&logoColor=e8924b&color=2a2d3d&labelColor=12131a)](https://archlinux.org/)
[![Hyprland](https://img.shields.io/badge/Hyprland-Wayland-d9a752?style=for-the-badge&labelColor=12131a)](https://hyprland.org/)
[![Strata](https://img.shields.io/badge/Strata%20%26%20Flea-Quattro%20Sync-637d68?style=for-the-badge&labelColor=12131a)](#what-is-themed)
[![License: MIT](https://img.shields.io/badge/Config%20License-MIT-c84630?style=for-the-badge&labelColor=12131a)](LICENSE)

<br />

### Quick One-Line Install (Omarchy 4.6+)

```bash
omarchy-theme-install https://github.com/techaeris/omarchy-theme-heiwa
```

</div>

---

## Overview

**HEIWA (平和 — *Peace & Serenity*)** brings the tranquil atmosphere of lantern-lit Kyoto alleyways, weathered cedar shrines, autumn maple gardens, and traditional Japanese woodblock & shoji craftsmanship to **Omarchy 4.6+**. Every color in [`colors.toml`](colors.toml) is validated to WCAG AA/AAA contrast standards via `omarchy agent look theme`—anchoring the desktop in **Kyoto Midnight** (`#12131a`), **Shou Sugi Ban Charred Cedar** (`#19181d`), **Natural Washi White** (`#ede8df`), **Andon Lantern Amber** (`#e8924b`), **Hinoki Gold** (`#d9a752`), **Indigo Shadow** (`#2a2d3d`), **Matcha Bamboo** (`#637d68`), **Cedar Bark** (`#8c6239`), and **Torii Vermilion** (`#c84630`).

Built natively on Omarchy 4.6's `colors.toml` template engine—shipping **zero `.lua` or terminal config overrides**—so both `omarchy-theme-install` and `./install.sh` apply cleanly without dropped files.

### What Is Themed

- **Omarchy 4.6 Native Palette ([`colors.toml`](colors.toml)):** Drives Hyprland `45deg` active border gradients (`Andon Lantern Amber → Hinoki Gold → Torii Vermilion`), inactive borders, **Ghostty**, **Alacritty**, **Foot**, **Kitty**, **Neovim**, **Helix**, **VS Code**, **Qt**, **Obsidian**, **fcitx5**, and RGB keyboard backlighting directly via Omarchy's template system.
- **Omarchy 4.6 Shell ([`shell.toml`](shell.toml)):** Skins the top bar, app launcher, Omarchy menu, notifications, OSD, polkit dialogs, carousel background switcher, and lockscreen with Kyoto Midnight & Shou Sugi Ban surfaces, Cedar Bark borders, Indigo Shadow selections, and Andon Lantern Amber focus rings.
- **System Monitors, Browsers & Icons ([`btop.theme`](btop.theme), [`chromium.theme`](chromium.theme), [`icons.theme`](icons.theme)):** Dedicated Kyoto Midnight & Hinoki Gold telemetry graphs for `btop`, matching Chromium/Helium browser chrome (`18,19,26`), and `Yaru-yellow` icon tinting.
- **GTK 3 & GTK 4 ([`gtk.css`](gtk.css) + optional sync hook):** Cohesive Kyoto Midnight views, Shou Sugi Ban cards, Indigo Shadow selections, and Lantern Amber accents across GTK dialogs and applications.
- **File Managers (Strata & Flea):** Live **Omarchy Quattro** theme sync out of the box for both **Strata** and **Flea**, plus a standalone [`strata.toml`](strata.toml) custom palette for Strata's theme library.
- **2 Optional Lockscreen Explorer Presets ([`lock-designs/HeiwaShoji.qml`](lock-designs/HeiwaShoji.qml) & [`lock-designs/HeiwaZen.qml`](lock-designs/HeiwaZen.qml)):** A **Centered Washi Shoji Pane** with vertical Japanese calligraphy (`平和`) and an **Asymmetric Right-Aligned Zen** layout with a vermilion Hanko seal clock wrapper.
- **Optional Extras ([`cursors/Heiwa-Hinoki/`](cursors/Heiwa-Hinoki/) & [`fastfetch/`](fastfetch/)):** Dual multi-size XCursor (`24`, `32`, `48` px) + native SVG Hyprcursor (`*.hlc`) pack with an 8-frame rotating **Enso (円相)** brush-stroke Zen circle spinner, plus a custom **Torii Gate & Pagoda** Fastfetch layout.

---

## Desktop Screenshots

<div align="center">
  <img src="preview.png" alt="HEIWA Desktop Showcase — Higashiyama Kyoto, Torii Fastfetch & Btop" width="100%" />
  <br />
  <em>Live Omarchy 4.6 desktop featuring the Plate 01 Higashiyama Woodblock Wallpaper, Torii &amp; Pagoda Fastfetch, and HEIWA btop with Lantern Amber → Hinoki Gold → Vermilion borders</em>
</div>

<br />

<div align="center">
  <img src="assets/fastfetch-showcase.webp" alt="Ghostty + Fastfetch HEIWA Torii Gate Showcase" width="88%" />
  <br />
  <em>Ghostty + Fastfetch showcasing the HEIWA Torii Gate &amp; Pagoda ASCII emblem and Kyoto Midnight palette</em>
</div>

<br />

| Optional Lockscreen — Washi Shoji Pane (`HeiwaShoji.qml`) | Optional Lockscreen — Right-Aligned Zen (`HeiwaZen.qml`) |
| :---: | :---: |
| ![HEIWA Shoji Lockscreen](assets/lockscreen-shoji-preview.webp) | ![HEIWA Zen Lockscreen](assets/lockscreen-zen-preview.webp) |

<div align="center">
  <em>Two optional <a href="#optional-lockscreens-lockscreen-explorer">Lockscreen Explorer presets</a>: Centered Washi Shoji Pane over Kakemono 04 (Momiji Garden) &amp; Asymmetric Right-Aligned Zen with Vermilion Hanko Seal over Plate 01 (Higashiyama)</em>
</div>

### Wallpaper Previews

| Plate 01 — Higashiyama, Kyoto (Artwork Left) | Plate 06 — Mt. Fuji & Chureito (Artwork Right) |
| :---: | :---: |
| [![Plate 01 Higashiyama](assets/preview-offset-01.webp)](backgrounds/heiwa_01_higashiyama_left.png) | [![Plate 06 Chureito Fuji](assets/preview-offset-06.webp)](backgrounds/heiwa_06_chureito_fuji_right.png) |

| Plate 13 — Momiji Garden, Sumi-e Nocturne (Left) | Plate 16 — Fushimi Inari, Sumi-e Nocturne (Right) |
| :---: | :---: |
| [![Plate 13 Momiji Garden](assets/preview-offset-13.webp)](backgrounds/heiwa_13_momiji_garden_sumie_left.png) | [![Plate 16 Fushimi Inari](assets/preview-offset-16.webp)](backgrounds/heiwa_16_fushimi_inari_sumie_right.png) |

| Kakemono 02 — Ninenzaka Dusk Scroll | Kakemono 09 — Meiji Jingu Cedar Torii Scroll |
| :---: | :---: |
| [![Kakemono 02 Ninenzaka](assets/preview-kakemono-02.webp)](backgrounds/heiwa_kakemono_02_ninenzaka.png) | [![Kakemono 09 Meiji Jingu](assets/preview-kakemono-09.webp)](backgrounds/heiwa_kakemono_09_meiji_jingu.png) |

---

## Color Palette (`Kyoto Midnight & Andon Lantern Amber`)

| Role | Name | Hex | Swatch |
| :--- | :--- | :---: | :---: |
| **Background / `color0`** | Kyoto Midnight Indigo | `#12131a` | ![#12131a](https://img.shields.io/badge/%20-12131a?style=flat-square&color=12131a) |
| **Dark Surface** | Shou Sugi Ban / Charred Cedar | `#19181d` | ![#19181d](https://img.shields.io/badge/%20-19181d?style=flat-square&color=19181d) |
| **Bright Black / `color8`** | Dark Cedar | `#1c1b21` | ![#1c1b21](https://img.shields.io/badge/%20-1c1b21?style=flat-square&color=1c1b21) |
| **Selection** | Indigo Shadow | `#2a2d3d` | ![#2a2d3d](https://img.shields.io/badge/%20-2a2d3d?style=flat-square&color=2a2d3d) |
| **Muted / Comments** | Slate Shingle | `#6b6d7c` | ![#6b6d7c](https://img.shields.io/badge/%20-6b6d7c?style=flat-square&color=6b6d7c) |
| **Primary Foreground / `color7`** | Natural Washi White | `#ede8df` | ![#ede8df](https://img.shields.io/badge/%20-ede8df?style=flat-square&color=ede8df) |
| **Bright White / `color15`** | Pure Washi | `#fcfaf6` | ![#fcfaf6](https://img.shields.io/badge/%20-fcfaf6?style=flat-square&color=fcfaf6) |
| **Primary Accent / Cursor / `color3`** | Andon Lantern Amber | `#e8924b` | ![#e8924b](https://img.shields.io/badge/%20-e8924b?style=flat-square&color=e8924b) |
| **Bright Yellow / `color11`** | Bright Amber | `#f5aa62` | ![#f5aa62](https://img.shields.io/badge/%20-f5aa62?style=flat-square&color=f5aa62) |
| **Secondary Accent / `color6`** | Hinoki Gold | `#d9a752` | ![#d9a752](https://img.shields.io/badge/%20-d9a752?style=flat-square&color=d9a752) |
| **Bright Cyan / `color14`** | Bright Hinoki | `#e8bd78` | ![#e8bd78](https://img.shields.io/badge/%20-e8bd78?style=flat-square&color=e8bd78) |
| **Red / `color1`** | Torii Vermilion / Hanko Red | `#c84630` | ![#c84630](https://img.shields.io/badge/%20-c84630?style=flat-square&color=c84630) |
| **Bright Red / `color9`** | Bright Vermilion | `#e0533c` | ![#e0533c](https://img.shields.io/badge/%20-e0533c?style=flat-square&color=e0533c) |
| **Green / `color2`** | Matcha / Bamboo Green | `#4a5d4e` | ![#4a5d4e](https://img.shields.io/badge/%20-4a5d4e?style=flat-square&color=4a5d4e) |
| **Bright Green / `color10`** | Bright Bamboo | `#637d68` | ![#637d68](https://img.shields.io/badge/%20-637d68?style=flat-square&color=637d68) |
| **Blue / `color4`** | Slate Indigo | `#34495e` | ![#34495e](https://img.shields.io/badge/%20-34495e?style=flat-square&color=34495e) |
| **Bright Blue / `color12`** | Bright Indigo | `#4a637a` | ![#4a637a](https://img.shields.io/badge/%20-4a637a?style=flat-square&color=4a637a) |
| **Magenta / `color5`** | Cedar Bark | `#8c6239` | ![#8c6239](https://img.shields.io/badge/%20-8c6239?style=flat-square&color=8c6239) |
| **Bright Magenta / `color13`** | Bright Cedar | `#a67c52` | ![#a67c52](https://img.shields.io/badge/%20-a67c52?style=flat-square&color=a67c52) |

---

## Wallpaper Collection (`30 × 2880×1800` @ `400 DPI`, 0% Cropped)

Every master wallpaper in [`backgrounds/`](backgrounds/) is rendered at exact `2880×1800` (16:10) with `400 DPI` metadata and **0% cropping** via [`scripts/generate-wallpapers.py`](scripts/generate-wallpapers.py). All 10 curated Japan photographs are unified with a filmic woodblock-print color grade (lantern-amber `#fcf3e3`/`#f5e6cc` highlights, midnight-indigo `#14151e` & charred-cedar `#1c1918` shadows, gentle dynamic-range compression, warm ambient lantern halation, and natural washi paper micro-grain).

### 20 × Offset Architectural Woodblock & Shoji Masters
A ~65% framed panel bound in weathered Shou Sugi Ban timber, nested Hinoki Gold (`#d9a752`) inlay, and Japanese Kumiko wooden joinery corner flourishes—alternating **Artwork Left / Typography Right** on odd plates and **Artwork Right / Typography Left** on even plates—paired with hand-brushed vertical kanji (`平和`), a carved square vermilion Hanko seal (`#c84630`), kanji location tags, geographic coordinates, Ginkgo/Sakura motifs, and `built by TECHAERIS`:

| File | Edition | Location | Layout |
| :--- | :--- | :--- | :--- |
| [`heiwa_01_higashiyama_left.png`](backgrounds/heiwa_01_higashiyama_left.png) | Serenity | **東山 // Higashiyama, Kyoto** | Artwork Left · Typography Right |
| [`heiwa_02_ninenzaka_right.png`](backgrounds/heiwa_02_ninenzaka_right.png) | Serenity | **二年坂 // Ninenzaka, Kyoto** | Artwork Right · Typography Left |
| [`heiwa_03_yumeya_left.png`](backgrounds/heiwa_03_yumeya_left.png) | Serenity | **夢屋 // Gion Yumeya, Kyoto** | Artwork Left · Typography Right |
| [`heiwa_04_momiji_garden_right.png`](backgrounds/heiwa_04_momiji_garden_right.png) | Serenity | **紅葉 // Momiji Garden, Kyoto** | Artwork Right · Typography Left |
| [`heiwa_05_fushimi_inari_left.png`](backgrounds/heiwa_05_fushimi_inari_left.png) | Serenity | **伏見稲荷 // Fushimi Inari, Kyoto** | Artwork Left · Typography Right |
| [`heiwa_06_chureito_fuji_right.png`](backgrounds/heiwa_06_chureito_fuji_right.png) | Serenity | **忠霊塔 // Mt. Fuji & Chureito** | Artwork Right · Typography Left |
| [`heiwa_07_yokocho_lantern_left.png`](backgrounds/heiwa_07_yokocho_lantern_left.png) | Serenity | **横丁 // Night Alley, Tokyo** | Artwork Left · Typography Right |
| [`heiwa_08_koi_sanctuary_right.png`](backgrounds/heiwa_08_koi_sanctuary_right.png) | Serenity | **錦鯉 // Koi Sanctuary, Kyoto** | Artwork Right · Typography Left |
| [`heiwa_09_meiji_jingu_left.png`](backgrounds/heiwa_09_meiji_jingu_left.png) | Serenity | **明治神宮 // Meiji Jingu, Tokyo** | Artwork Left · Typography Right |
| [`heiwa_10_fujiden_alley_right.png`](backgrounds/heiwa_10_fujiden_alley_right.png) | Serenity | **ふじでん // Asakusa Alley, Tokyo** | Artwork Right · Typography Left |
| [`heiwa_11_ninenzaka_sumie_left.png`](backgrounds/heiwa_11_ninenzaka_sumie_left.png) | Sumi-e Nocturne | **二年坂 // Ninenzaka, Kyoto** | Artwork Left · Typography Right |
| [`heiwa_12_higashiyama_sumie_right.png`](backgrounds/heiwa_12_higashiyama_sumie_right.png) | Sumi-e Nocturne | **東山 // Higashiyama, Kyoto** | Artwork Right · Typography Left |
| [`heiwa_13_momiji_garden_sumie_left.png`](backgrounds/heiwa_13_momiji_garden_sumie_left.png) | Sumi-e Nocturne | **紅葉 // Momiji Garden, Kyoto** | Artwork Left · Typography Right |
| [`heiwa_14_yumeya_sumie_right.png`](backgrounds/heiwa_14_yumeya_sumie_right.png) | Sumi-e Nocturne | **夢屋 // Gion Yumeya, Kyoto** | Artwork Right · Typography Left |
| [`heiwa_15_chureito_fuji_sumie_left.png`](backgrounds/heiwa_15_chureito_fuji_sumie_left.png) | Sumi-e Nocturne | **忠霊塔 // Mt. Fuji & Chureito** | Artwork Left · Typography Right |
| [`heiwa_16_fushimi_inari_sumie_right.png`](backgrounds/heiwa_16_fushimi_inari_sumie_right.png) | Sumi-e Nocturne | **伏見稲荷 // Fushimi Inari, Kyoto** | Artwork Right · Typography Left |
| [`heiwa_17_koi_sanctuary_sumie_left.png`](backgrounds/heiwa_17_koi_sanctuary_sumie_left.png) | Sumi-e Nocturne | **錦鯉 // Koi Sanctuary, Kyoto** | Artwork Left · Typography Right |
| [`heiwa_18_yokocho_lantern_sumie_right.png`](backgrounds/heiwa_18_yokocho_lantern_sumie_right.png) | Sumi-e Nocturne | **横丁 // Night Alley, Tokyo** | Artwork Right · Typography Left |
| [`heiwa_19_fujiden_alley_sumie_left.png`](backgrounds/heiwa_19_fujiden_alley_sumie_left.png) | Sumi-e Nocturne | **ふじでん // Asakusa Alley, Tokyo** | Artwork Left · Typography Right |
| [`heiwa_20_meiji_jingu_sumie_right.png`](backgrounds/heiwa_20_meiji_jingu_sumie_right.png) | Sumi-e Nocturne | **明治神宮 // Meiji Jingu, Tokyo** | Artwork Right · Typography Left |

### 10 × Full-Width Centered Kakemono / Scroll Variants
Full-width centered hanging-scroll frames mounted with dark cedar scroll rollers (*jiku*), Hinoki Gold end caps (*jikusaki*), and pure `#12131a` outer edges for multi-monitor setups (`heiwa_kakemono_01_higashiyama.png` through `heiwa_kakemono_10_fujiden_alley.png`).

---

## Multi-Monitor & Ultrawide Auto-Adaptation

All 30 master wallpapers are authored at `2880×1800` (16:10) with pure Kyoto Midnight (`#12131a`) outer margins so 16:10 displays render natively with zero modification. When paired with external **16:9**, **21:9**, **32:9** ultrawide, or rotated portrait displays, [`scripts/adapt-wallpapers.sh`](scripts/adapt-wallpapers.sh) automatically extends the dark Shou Sugi Ban canvas without cropping or stretching:

- **Dynamic Output Detection:** Queries every active output via `hyprctl monitors -j` (accounting for resolution and rotation `transform`).
- **Native Displays Untouched:** Any monitor matching the wallpaper's native aspect ratio uses the original file directly.
- **Seamless Borderless Edge Blending:** Caches exact target-resolution canvases in `~/.cache/omarchy-bg-adapted/` extending `#12131a` edges seamlessly.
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
| **HEIWA Shoji** *(Centered Washi Shoji Pane)* | [`lock-designs/HeiwaShoji.qml`](lock-designs/HeiwaShoji.qml) | `my-heiwashoji` | Centered Kakemono Scrolls & General Wallpapers |
| **HEIWA Zen** *(Asymmetric Right-Aligned Hanko Seal)* | [`lock-designs/HeiwaZen.qml`](lock-designs/HeiwaZen.qml) | `my-heiwazen` | Odd Offset Framed Woodblock Masters (Artwork Left) |

### Installing the Optional Lockscreens

```bash
# 1. Copy one or both presets into Lockscreen Explorer's custom designs directory
mkdir -p ~/.config/omarchy/lock-designs
cp lock-designs/HeiwaShoji.qml lock-designs/HeiwaZen.qml ~/.config/omarchy/lock-designs/

# 2. Rescan custom designs in Lockscreen Explorer
omarchy-shell lock rescanDesigns

# 3. Activate your preferred variant
omarchy-shell lock setDesign my-heiwashoji   # Centered Washi Shoji Pane
omarchy-shell lock setDesign my-heiwazen     # Asymmetric Right-Aligned Zen

# Optional: preview either variant without locking (press Esc to close)
omarchy-shell lock previewDesign my-heiwashoji
omarchy-shell lock previewDesign my-heiwazen
```

---

## Extras

### Heiwa-Hinoki Cursor Pack (XCursor + Hyprcursor)

A custom Japanese woodcraft vector cursor set in [`cursors/Heiwa-Hinoki/`](cursors/Heiwa-Hinoki/) forged in deep Charred Cedar (`#1c1918`), warm Hinoki Gold (`#d9a752`), Andon Lantern Amber (`#e8924b`), Natural Washi (`#fcfaf6`), and Torii Vermilion (`#c84630`) highlights. Ships with both **multi-size XCursor binaries** (`24`, `32`, `48` px + `index.theme`) for GTK/Qt/XWayland apps and **native SVG Hyprcursors** (`hyprcursors/*.hlc` + `manifest.hl`) for crisp HiDPI scaling on Hyprland, including an **8-frame rotating Enso (円相) brush-stroke Zen circle** spinner for `wait` and `progress`.

<div align="center">
  <img src="assets/cursor-preview.webp" alt="Heiwa-Hinoki XCursor and Hyprcursor Theme Preview" width="100%" />
</div>

```bash
# 1. Install into your user icon/cursor directory
mkdir -p ~/.local/share/icons
cp -r cursors/Heiwa-Hinoki ~/.local/share/icons/

# 2. Apply immediately in Hyprland
hyprctl setcursor Heiwa-Hinoki 24

# 3. Persist across sessions in Omarchy 4.6+ (~/.config/hypr/envs.lua):
#      hl.env("XCURSOR_THEME", "Heiwa-Hinoki")
#      hl.env("HYPRCURSOR_THEME", "Heiwa-Hinoki")
```

### HEIWA Fastfetch Layout (Torii Gate & Pagoda)

A custom Kyoto Midnight, Hinoki Gold & Torii Vermilion Fastfetch layout in [`fastfetch/`](fastfetch/) pairing a stylized **Torii Gate & Pagoda** ASCII emblem ([`fastfetch/heiwa-torii.txt`](fastfetch/heiwa-torii.txt)) with a matching system summary ([`fastfetch/config.jsonc`](fastfetch/config.jsonc)) labeled **`HEIWA • Japanese Serenity Theme • built by TECHAERIS`**.

```bash
# Install the HEIWA Fastfetch config & ASCII art
mkdir -p ~/.config/fastfetch
cp fastfetch/config.jsonc fastfetch/heiwa-torii.txt ~/.config/fastfetch/

# Run Fastfetch
fastfetch

# Optional: also use the HEIWA Torii emblem as your Omarchy About logo
omarchy branding about ~/.config/fastfetch/heiwa-torii.txt
```

### Custom ASCII Screensaver

A custom Kyoto Midnight & Torii Vermilion UTF-8 block-art screensaver in [`screensaver/heiwa.txt`](screensaver/heiwa.txt) featuring a Shinto Torii gate framed inside a Zen Ensō arc and bold **`HEIWA`** block typography sized cleanly for Omarchy 4.6+'s native screensaver without wrapping.

<div align="center">
  <img src="assets/screensaver-preview.webp" alt="HEIWA — Kyoto Midnight & Torii Vermilion Custom ASCII Screensaver Preview" width="100%" />
</div>

```bash
mkdir -p ~/.config/omarchy/branding
cp screensaver/heiwa.txt ~/.config/omarchy/branding/screensaver.txt
omarchy launch screensaver force
```

### Discord / Vencord Theme

A self-contained [`vencord.theme.css`](vencord.theme.css) theme file (compatible with **Vencord**, **Vesktop**, and **BetterDiscord**, with zero external `@import` dependencies) is included at the repository root to bring **HEIWA**'s Kyoto Midnight and Andon Lantern Amber palette to Discord.

1. Drop [`vencord.theme.css`](vencord.theme.css) into your Discord client's `themes/` folder (for example `~/.config/vesktop/themes/`, `~/.config/Vencord/themes/`, or `~/.config/BetterDiscord/themes/`):
   ```bash
   # Example for Vesktop (adjust path for Vencord or BetterDiscord)
   mkdir -p ~/.config/vesktop/themes
   cp vencord.theme.css ~/.config/vesktop/themes/heiwa.theme.css
   ```
2. Open Discord/Vesktop → **Settings → Themes** (or **Vencord → Themes**) and enable **HEIWA (平和)**.

---

## Installation

### Option 1: Native Omarchy 4.6+ One-Line Install

```bash
omarchy-theme-install https://github.com/techaeris/omarchy-theme-heiwa
```

*(Because this theme uses Omarchy 4.6's native `colors.toml` template engine with zero `.lua` or terminal overrides, `omarchy-theme-install` installs the complete palette, shell styling, `btop.theme`, `chromium.theme`, `icons.theme`, and all 30 wallpapers cleanly out of the box.)*

### Option 2: Full Installer Script (Adds Multi-Monitor Auto-Adaptation Hooks, GTK 3/4 Sync & Strata Palette)

```bash
git clone https://github.com/techaeris/omarchy-theme-heiwa.git
cd omarchy-theme-heiwa
./install.sh
omarchy-theme-set heiwa
```

### Cycling Wallpapers

- Press **`Super + Ctrl + Space`** to open Omarchy's visual background carousel switcher.
- Run **`omarchy theme bg next`** to cycle through all 30 high-DPI wallpapers.

---

## Artwork Attribution & Credits

- **Source Photography (Unsplash):** All source photography featured across the 30 master HEIWA wallpapers is curated from **[Unsplash](https://unsplash.com/)** under the Unsplash License (photographers include Clay Banks, Deric Yu, Fabio Montello, Jaipreet Singh, Lin Mei, Lucas Calloch, Moiz K Malik, Shigeki Wakabayashi, Sorasak, and Tobias Reich). Every photograph was framed at `2880×1800` (`400 DPI`) with 0% cropping.
- **Theme Engineering, Woodblock Grading & Extras (`built by TECHAERIS`):** All theme configuration files, color palette definitions, unified Japanese Serenity woodblock/film color grading pipeline (`scripts/generate-wallpapers.py`), offset Shoji/Kumiko & Kakemono architectural framing, multi-monitor adaptation scripts & hooks, Lockscreen Explorer QML presets (`HeiwaShoji.qml` & `HeiwaZen.qml`), `Heiwa-Hinoki` XCursor/Hyprcursor pack, Fastfetch Torii Gate & Pagoda ASCII art, and repository branding (`assets/heiwa-banner.png` & `assets/heiwa-logo.png`) were built by **Techaeris (Alex Hernandez)**.

---

## License

- **Theme & Bundled Assets ([MIT License](LICENSE)):** All theme configuration files, color palette definitions, TOML/CSS stylesheets, hooks, scripts, Lockscreen Explorer QML layouts (`lock-designs/`), `Heiwa-Hinoki` cursors (`cursors/Heiwa-Hinoki/`), and `fastfetch` art (`fastfetch/`) are released under the **MIT License** ([`LICENSE`](LICENSE)).
- **Photography Attribution:** All underlying source photographs are curated from **[Unsplash](https://unsplash.com/)** and remain subject to the Unsplash License.

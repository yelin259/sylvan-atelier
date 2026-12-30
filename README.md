# Sylvan Atelier

> **Seamless Liquid Glass × Dual-Tone Academic Textbook Typography for Obsidian**  
> 无缝通透液态玻璃 × 双色专业数学教辅排印 · Obsidian 桌面端主题

[![Obsidian](https://img.shields.io/badge/Obsidian-v1.6%2B-7c3aed?logo=obsidian&logoColor=white)](https://obsidian.md)
[![Version](https://img.shields.io/badge/Version-1.3.0-14635d)](#installation--安装方式)
[![Style Settings](https://img.shields.io/badge/Style%20Settings-Supported-123e73)](https://github.com/mgmeyers/obsidian-style-settings)
[![License: MIT](https://img.shields.io/badge/Code%20License-MIT-blue.svg)](LICENSE)

---

## Preview / 实景预览

### Light Mode · Azure Bay Liquid Glass × Pine-Teal Monograph
![Sylvan Atelier Light Mode](screenshots/light-preview.png)

### Dark Mode · Deep Sea Moonlight Glass × Ice-Blue Monograph
![Sylvan Atelier Dark Mode](screenshots/dark-preview.png)

---

## Highlights / 核心特性

- **Seamless Full-Window Liquid Glass（整窗无缝液态玻璃）**  
  Unified translucent backdrop flowing smoothly across the left ribbon, sidebar, titlebar, and editor pane with subtle optical refraction borders—no harsh white boxes or dark seam gaps.
- **Dual-Tone Academic Textbook Hierarchy（双色专业教辅四级标题体系）**
  - `H1` / Inline Title: Centered monograph header with hairline rule.
  - `H2`: Textbook module ribbon (`4px` pine-teal anchor bar + fading translucent mist + classic serif `§` section emblem).
  - `H3`: Clean `2.5px` left hairline + deep pine-teal subheading.
  - `H4`: Crisp Prussian ink-blue sub-item.
  - Opt-in authentic LaTeX multi-level numbering (`§ 1` → `1.1` → `1.1.1`) in Reading View via Style Settings or per-note `cssclasses: [latex-num]`.
- **True Synthetic Bold for `LXGW WenKai GB`（纯正霞鹜文楷原生合成真粗体）**  
  Eliminates macOS CoreText fallback to Heiti/PingFang when only `LXGW WenKai GB Medium` is installed, pairing crisp true bold strokes with 5 live-switchable **bold** presets (Prussian Indigo Glow / Soft Periwinkle / Cinnabar Annotation / Pine-Teal Ink / Minimal Black).
- **LaTeX Monograph Components out of the Box（开箱即用的学术排印组件）**
  - **Unboxed Display Equations** (`$$...$$`) with automatic right-aligned serif numbering `(1)` in Reading View.
  - **Booktabs Three-Line Tables** (`1.6px` top/bottom heavy rules, zero vertical borders).
  - **Editorial Callouts** (zero CM6 double-frame clutter): Dual-rule `[!abstract]` / `[!summary]`, AMS-style `[!theorem]` / `[!lemma]`, and `[!proof]` with automatic right-aligned QED square `□`.
  - **Hairline Archival YAML Frontmatter**: Compact borderless top/bottom hairline properties panel with hover-reveal `+ Add property`.
  - **Eye-Friendly 6-Color Watercolor Highlights** (`==...==` and `<mark style="background: ...">`) automatically luminance-calibrated for both Light & Dark modes.

---

## Installation / 安装方式

### Method 1: Install via BRAT (Recommended / 推荐)
1. Install the community plugin **Obsidian42 - BRAT**.
2. Open **Settings → BRAT → Add Beta Theme**.
3. Enter `yelin259/sylvan-atelier` and confirm.
4. Go to **Settings → Appearance → Themes** and select **Sylvan Atelier**.

### Method 2: Manual Installation / 手动安装
1. Download `theme.css` and `manifest.json` from the repository root (or the [latest Release](https://github.com/yelin259/sylvan-atelier/releases)).
2. Place both files into `<YourVault>/.obsidian/themes/Sylvan Atelier/`.
3. Enable **Sylvan Atelier** in **Settings → Appearance → Themes**.

### Recommended Companion Setup / 推荐配套
- **Font**: Install [**LXGW WenKai GB (霞鹜文楷 GB)**](https://github.com/lxgw/LxgwWenKai-GB) on your system for the intended calligraphic + academic typography. (Leave Obsidian's *Text font* and *Interface font* settings blank so the theme's `@font-face` binding takes full effect.)
- **Plugin**: Install [**Style Settings**](https://github.com/mgmeyers/obsidian-style-settings) to fine-tune blur radius (`12px`), glass opacity (`0.50` pane / `0.34` sidebar), bold emphasis preset (5 options), reading line width, and LaTeX toggles live.

---

## Markdown Quick Reference / 排印速查

```markdown
---
cssclasses: [latex-num]   # Optional: enable § 1 / 1.1 / 1.1.1 auto-numbering on this note
---

> [!abstract] 摘要
> Dual-rule Booktabs abstract floating directly on translucent glass.

> [!theorem] Theorem 1.1 (Dini's Theorem)
> If a monotone sequence of continuous functions converges pointwise to a continuous limit on a compact set $K$, the convergence is uniform.

> [!proof] Proof
> Apply the Heine-Borel finite subcover theorem to $U_n = \{x \in K : |f_n(x) - f(x)| < \varepsilon\}$.
```

---

## Custom Wallpapers & Lightweight Build / 自定义壁纸与纯 CSS 轻量构建

You can swap wallpapers in two ways:
1. **No build required**: Paste any image URL in **Style Settings → Sylvan Atelier → Custom Wallpaper (`url("https://...")`)**, or toggle **Pure No-Wallpaper Mode** for clean paper/midnight backdrops.
2. **Offline local embedding (zero external network requests)**:
   ```bash
   # Embed your own local light/dark wallpapers into theme.css
   python3 build.py --light-bg /path/to/light.jpg --dark-bg /path/to/dark.jpg

   # Optionally copy directly into your Obsidian vault
   python3 build.py --install /path/to/YourVault

   # Or build a lightweight pure-CSS gradient version (~55 KB, zero embedded images)
   python3 build.py --no-embed
   ```

---

## License & Artwork Notice / 开源协议与壁纸说明

- All CSS source code and build scripts in this repository are licensed under the [MIT License](LICENSE).
- The bundled default preview wallpapers under `assets/` (and embedded in default `theme.css`) are third-party artworks included strictly for personal aesthetic demonstration and non-commercial preview. All rights belong to their respective creators and copyright holders. If you are a rights holder and would like an image removed, please open an issue and it will be taken down immediately. Users who prefer a zero-image distribution can run `python3 build.py --no-embed`.

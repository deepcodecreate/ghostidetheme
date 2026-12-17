# Crown Street — Ghost IDE Theme

A dark, high-contrast **image theme** for Ghost IDE. The palette is pulled straight from the wallpaper: deep black, coral-pink and orange accents, warm gold highlights, and a cool steel-blue/silver counterpart.

---

## Identity Card

| Field            | Value                                                    |
|------------------|----------------------------------------------------------|
| **Name**         | Crown Street                                             |
| **Version**      | 1.0.0                                                    |
| **Author**       | Ghost                                                    |
| **Created**      | 2026-10-20                                               |
| **Target app**   | Ghost IDE (`ir.hanzodev1375.ghostide`)                   |
| **Theme file**   | `crown-street.gth`                                       |
| **Type**         | Dark · image theme (transparent window, wallpaper behind)|
| **Wallpaper**    | `background.jpg` — 1440 × 2561 px, portrait              |
| **Image path**   | `./background.jpg` (relative to the `.gth` file)         |
| **Blur**         | `0` (sharp image)                                        |
| **Overlay**      | 55 % black over the wallpaper (`activity.background`)    |
| **Color format** | Android ARGB — `#RRGGBB` (opaque) or `#AARRGGBB` (with alpha) |
| **Blocks**       | `activity` · `editor` · `widget` · `material3` (all keys defined) |

---

## Package Contents

```
crown-street/
├── crown-street.gth   ← the theme (JSON)
├── background.jpg     ← wallpaper, must stay next to the .gth
└── README.md          ← this file
```

> The `.gth` and `background.jpg` must stay in the **same folder**, because the theme loads the image through the relative path `./background.jpg`.

---

## How to Apply

1. Extract the zip anywhere in Ghost IDE's storage (keep the three files together).
2. Open the **File Manager** and tap `crown-street.gth`.
3. Choose **Apply** — the whole app switches instantly.
4. To tweak colors, choose **Edit** (✎) for the visual editor, or use *Edit source* for raw JSON.

---

## Palette

| Role                     | Hex         | Where it comes from in the wallpaper                 |
|--------------------------|-------------|------------------------------------------------------|
| Accent / primary         | `#FF8673`   | Coral-pink of the inner ears                         |
| Keywords, HTML tags      | `#FF7B57`   | Orange-coral of the orange fur and ears              |
| Literals, attribute names| `#F5C16C`   | Warm gold highlights on the orange fur               |
| Functions                | `#8FB4F0`   | Blue-gray fur (`#454657`), lifted for readability    |
| Identifiers              | `#D2DCF2`   | Pale ice tone of the same blue-gray family           |
| Operators                | `#C5CAD6`   | Silver of the chains and watches                     |
| Annotations              | `#F28BB0`   | Pink bridge between coral and blue                   |
| Attribute values         | `#8FD3C8`   | Cool mint, kept only for contrast between tokens     |
| Main text                | `#EDEDF0`   | Softened white of the sneakers and gloves            |
| Comments                 | `#7C7E88`   | Neutral gray, deliberately dim                       |
| Surfaces (Material 3)    | `#050505` – `#27272B` | Black sofa and background, five layered tones |

Rainbow brackets (levels 1–6): coral → gold → ice blue → pink → mint → silver.

---

## Design Decisions

- **Image-theme rule followed:** `activity.statusBar`, `activity.navigationBar`, `widget.background`, `editor.wholeBackground` and `editor.lineNumberBackground` are fully transparent so the wallpaper shows through.
- **One dark overlay only:** `activity.background` is `#8C000000` (≈ 55 % black). Over the black areas of the picture the contrast is very high; only over the small bright spots (white sneakers, gloves) text is a bit dimmer — raise the alpha if that bothers you.
- **Floating UI is translucent but readable:** menus, autocomplete, hover, signature and diagnostic popups use 70–90 % dark backgrounds with an accent border.
- **Selection and highlights are translucent coral/gold** so text underneath never loses contrast.
- **Material 3 pairs are kept consistent:** every color has its matching `on…` color for readable buttons, dialogs, switches and tabs.

---

## Quick Tuning

| I want…                         | Change this key                                   |
|---------------------------------|---------------------------------------------------|
| Brighter wallpaper              | Lower the alpha in `activity.background` (`#8C…` → `#66…`) |
| Easier-to-read code             | Raise the alpha (`#8C…` → `#B3…`)                 |
| Soft, blurred wallpaper         | `widget.blursize` → a value between `1` and `25`  |
| A different accent color        | `widget.accent`, `material3.primary`, `editor.selectionInsert` (and its `on…` pair) |
| Use your own image              | Replace `background.jpg` (or edit `widget.imagepath`) |

---

## Notes & Credits

- Theme design and palette: **Ghost**.
- Wallpaper artwork is supplied by the author for personal use; its rights remain with the original owners. Replace `background.jpg` with your own image before redistributing the theme.
- Fully compatible with the standard Ghost IDE `.gth` format (4 blocks: `activity`, `editor`, `widget`, `material3`).

## Changelog

- **1.0.0** — Initial release.

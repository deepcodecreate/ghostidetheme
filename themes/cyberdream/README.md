# Cyberdream

Futuristic neon theme with a deep graphite background and electric colors.

## Features
- Dark theme, base background `#16181a`
- Foreground `#ffffff`, comments `#7b8496`
- Signature colors: accent `#5ea1ff`, secondary `#5ef1ff`, tertiary `#ff5ef1`
- Complete Material 3 color system derived from the accent colors, with matching `on...` pairs for readable contrast
- Syntax colors auto-checked for readable contrast against the background

## Palette
| Role | Color |
|------|-------|
| Background | `#16181a` |
| Panel / surface | `#0f1011` |
| Current line | `#1e2124` |
| Border / divider | `#3c4048` |
| Selection | `#3c4048` |
| Text | `#ffffff` |
| Comment | `#7b8496` |
| Keyword | `#bd5eff` |
| String / literal | `#5eff6c` |
| Function | `#5ea1ff` |
| Variable | `#ffffff` |
| Annotation | `#ffbd5e` |
| Operator | `#5ef1ff` |
| HTML tag | `#ff5ea0` |
| Attribute name | `#ffbd5e` |
| Attribute value | `#5eff6c` |
| Error | `#ff6e5e` |
| Warning | `#ffbd5e` |
| Info / typo | `#5ef1ff` |

## Structure
`cyberdream.gth` is a JSON file with the four blocks Ghost IDE expects:
- `activity` - window background, status bar, navigation bar
- `editor` - syntax colors, selection, scrollbar, autocomplete, tooltips, minimap, bracket levels
- `widget` - UI widgets, FAB, tabs, menus (`imagepath` empty, `blursize` 1)
- `material3` - full Material 3 color scheme (primary / secondary / tertiary / error / surfaces)

## Apply
1. Extract this zip and open `cyberdream.gth` in the File Manager.
2. Tap **Apply**.

## Credits
Palette inspired by: Cyberdream by scottmckendry. Recreated for Ghost IDE; not affiliated with the original authors.

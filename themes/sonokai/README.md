# Sonokai

High-contrast, colorful dark theme inspired by Monokai Pro with a slate background.

## Features
- Dark theme, base background `#2c2e34`
- Foreground `#e2e2e3`, comments `#7f8490`
- Signature colors: accent `#76cce0`, secondary `#9ed072`, tertiary `#b39df3`
- Complete Material 3 color system derived from the accent colors, with matching `on...` pairs for readable contrast
- Syntax colors auto-checked for readable contrast against the background

## Palette
| Role | Color |
|------|-------|
| Background | `#2c2e34` |
| Panel / surface | `#222327` |
| Current line | `#33353f` |
| Border / divider | `#3b3e48` |
| Selection | `#414550` |
| Text | `#e2e2e3` |
| Comment | `#7f8490` |
| Keyword | `#fc5d7c` |
| String / literal | `#e7c664` |
| Function | `#9ed072` |
| Variable | `#e2e2e3` |
| Annotation | `#f39660` |
| Operator | `#fc5d7c` |
| HTML tag | `#fc5d7c` |
| Attribute name | `#9ed072` |
| Attribute value | `#e7c664` |
| Error | `#fc5d7c` |
| Warning | `#e7c664` |
| Info / typo | `#76cce0` |

## Structure
`sonokai.gth` is a JSON file with the four blocks Ghost IDE expects:
- `activity` - window background, status bar, navigation bar
- `editor` - syntax colors, selection, scrollbar, autocomplete, tooltips, minimap, bracket levels
- `widget` - UI widgets, FAB, tabs, menus (`imagepath` empty, `blursize` 1)
- `material3` - full Material 3 color scheme (primary / secondary / tertiary / error / surfaces)

## Apply
1. Extract this zip and open `sonokai.gth` in the File Manager.
2. Tap **Apply**.

## Credits
Palette inspired by: Sonokai by sainnhe (default style). Recreated for Ghost IDE; not affiliated with the original authors.

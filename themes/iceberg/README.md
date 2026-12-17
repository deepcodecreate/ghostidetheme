# Iceberg

Cool, well-balanced dark blue theme that stays easy on the eyes.

## Features
- Dark theme, base background `#161821`
- Foreground `#c6c8d1`, comments `#6b7089`
- Signature colors: accent `#84a0c6`, secondary `#89b8c2`, tertiary `#a093c7`
- Complete Material 3 color system derived from the accent colors, with matching `on...` pairs for readable contrast
- Syntax colors auto-checked for readable contrast against the background

## Palette
| Role | Color |
|------|-------|
| Background | `#161821` |
| Panel / surface | `#0f1117` |
| Current line | `#1e2132` |
| Border / divider | `#2e3244` |
| Selection | `#2a3158` |
| Text | `#c6c8d1` |
| Comment | `#6b7089` |
| Keyword | `#84a0c6` |
| String / literal | `#b4be82` |
| Function | `#89b8c2` |
| Variable | `#c6c8d1` |
| Annotation | `#e2a478` |
| Operator | `#84a0c6` |
| HTML tag | `#e27878` |
| Attribute name | `#e2a478` |
| Attribute value | `#b4be82` |
| Error | `#e27878` |
| Warning | `#e2a478` |
| Info / typo | `#89b8c2` |

## Structure
`iceberg.gth` is a JSON file with the four blocks Ghost IDE expects:
- `activity` - window background, status bar, navigation bar
- `editor` - syntax colors, selection, scrollbar, autocomplete, tooltips, minimap, bracket levels
- `widget` - UI widgets, FAB, tabs, menus (`imagepath` empty, `blursize` 1)
- `material3` - full Material 3 color scheme (primary / secondary / tertiary / error / surfaces)

## Apply
1. Extract this zip and open `iceberg.gth` in the File Manager.
2. Tap **Apply**.

## Credits
Palette inspired by: Iceberg by cocopon. Recreated for Ghost IDE; not affiliated with the original authors.

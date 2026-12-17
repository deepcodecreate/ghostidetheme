# Srcery

Warm, retro dark theme with strong contrast and a cream foreground.

## Features
- Dark theme, base background `#1c1b19`
- Foreground `#fce8c3`, comments `#918175`
- Signature colors: accent `#fbb829`, secondary `#68a8e4`, tertiary `#ff5c8f`
- Complete Material 3 color system derived from the accent colors, with matching `on...` pairs for readable contrast
- Syntax colors auto-checked for readable contrast against the background

## Palette
| Role | Color |
|------|-------|
| Background | `#1c1b19` |
| Panel / surface | `#121110` |
| Current line | `#262626` |
| Border / divider | `#303030` |
| Selection | `#444444` |
| Text | `#fce8c3` |
| Comment | `#918175` |
| Keyword | `#f75341` |
| String / literal | `#98bc37` |
| Function | `#fbb829` |
| Variable | `#fce8c3` |
| Annotation | `#ff8700` |
| Operator | `#baa67f` |
| HTML tag | `#f75341` |
| Attribute name | `#ff8700` |
| Attribute value | `#98bc37` |
| Error | `#ef2f27` |
| Warning | `#fbb829` |
| Info / typo | `#68a8e4` |

## Structure
`srcery.gth` is a JSON file with the four blocks Ghost IDE expects:
- `activity` - window background, status bar, navigation bar
- `editor` - syntax colors, selection, scrollbar, autocomplete, tooltips, minimap, bracket levels
- `widget` - UI widgets, FAB, tabs, menus (`imagepath` empty, `blursize` 1)
- `material3` - full Material 3 color scheme (primary / secondary / tertiary / error / surfaces)

## Apply
1. Extract this zip and open `srcery.gth` in the File Manager.
2. Tap **Apply**.

## Credits
Palette inspired by: Srcery by Srcery Colors. Recreated for Ghost IDE; not affiliated with the original authors.

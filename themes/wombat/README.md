# Wombat

Classic warm-gray dark theme with soft, pleasant contrast.

## Features
- Dark theme, base background `#242424`
- Foreground `#f6f3e8`, comments `#99968b`
- Signature colors: accent `#8ac6f2`, secondary `#cae682`, tertiary `#e5786d`
- Complete Material 3 color system derived from the accent colors, with matching `on...` pairs for readable contrast
- Syntax colors auto-checked for readable contrast against the background

## Palette
| Role | Color |
|------|-------|
| Background | `#242424` |
| Panel / surface | `#1b1b1b` |
| Current line | `#2d2d2d` |
| Border / divider | `#3a3a3a` |
| Selection | `#444444` |
| Text | `#f6f3e8` |
| Comment | `#99968b` |
| Keyword | `#8ac6f2` |
| String / literal | `#95e454` |
| Function | `#cae682` |
| Variable | `#f6f3e8` |
| Annotation | `#d4d987` |
| Operator | `#e7f6da` |
| HTML tag | `#8ac6f2` |
| Attribute name | `#cae682` |
| Attribute value | `#95e454` |
| Error | `#e5786d` |
| Warning | `#d4d987` |
| Info / typo | `#8ac6f2` |

## Structure
`wombat.gth` is a JSON file with the four blocks Ghost IDE expects:
- `activity` - window background, status bar, navigation bar
- `editor` - syntax colors, selection, scrollbar, autocomplete, tooltips, minimap, bracket levels
- `widget` - UI widgets, FAB, tabs, menus (`imagepath` empty, `blursize` 1)
- `material3` - full Material 3 color scheme (primary / secondary / tertiary / error / surfaces)

## Apply
1. Extract this zip and open `wombat.gth` in the File Manager.
2. Tap **Apply**.

## Credits
Palette inspired by: Wombat by Lars H. Nielsen. Recreated for Ghost IDE; not affiliated with the original authors.

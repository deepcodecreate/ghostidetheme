# Tender

Warm charcoal theme with soft cyan, lime and amber accents.

## Features
- Dark theme, base background `#282828`
- Foreground `#eeeeee`, comments `#747474`
- Signature colors: accent `#73cef4`, secondary `#c9d05c`, tertiary `#d3b987`
- Complete Material 3 color system derived from the accent colors, with matching `on...` pairs for readable contrast
- Syntax colors auto-checked for readable contrast against the background

## Palette
| Role | Color |
|------|-------|
| Background | `#282828` |
| Panel / surface | `#1d1d1d` |
| Current line | `#323232` |
| Border / divider | `#3c3c3c` |
| Selection | `#484848` |
| Text | `#eeeeee` |
| Comment | `#747474` |
| Keyword | `#b3deef` |
| String / literal | `#c9d05c` |
| Function | `#73cef4` |
| Variable | `#eeeeee` |
| Annotation | `#ffc24b` |
| Operator | `#d3b987` |
| HTML tag | `#f43753` |
| Attribute name | `#ffc24b` |
| Attribute value | `#c9d05c` |
| Error | `#f43753` |
| Warning | `#ffc24b` |
| Info / typo | `#73cef4` |

## Structure
`tender.gth` is a JSON file with the four blocks Ghost IDE expects:
- `activity` - window background, status bar, navigation bar
- `editor` - syntax colors, selection, scrollbar, autocomplete, tooltips, minimap, bracket levels
- `widget` - UI widgets, FAB, tabs, menus (`imagepath` empty, `blursize` 1)
- `material3` - full Material 3 color scheme (primary / secondary / tertiary / error / surfaces)

## Apply
1. Extract this zip and open `tender.gth` in the File Manager.
2. Tap **Apply**.

## Credits
Palette inspired by: Tender by jacoborus. Recreated for Ghost IDE; not affiliated with the original authors.

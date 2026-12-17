# Oxocarbon

IBM Carbon inspired dark theme with crisp blue, teal and magenta accents.

## Features
- Dark theme, base background `#161616`
- Foreground `#f2f4f8`, comments `#6f6f6f`
- Signature colors: accent `#78a9ff`, secondary `#3ddbd9`, tertiary `#be95ff`
- Complete Material 3 color system derived from the accent colors, with matching `on...` pairs for readable contrast
- Syntax colors auto-checked for readable contrast against the background

## Palette
| Role | Color |
|------|-------|
| Background | `#161616` |
| Panel / surface | `#0f0f0f` |
| Current line | `#262626` |
| Border / divider | `#393939` |
| Selection | `#3d3d3d` |
| Text | `#f2f4f8` |
| Comment | `#6f6f6f` |
| Keyword | `#78a9ff` |
| String / literal | `#42be65` |
| Function | `#be95ff` |
| Variable | `#f2f4f8` |
| Annotation | `#ff7eb6` |
| Operator | `#3ddbd9` |
| HTML tag | `#ee5396` |
| Attribute name | `#33b1ff` |
| Attribute value | `#42be65` |
| Error | `#ee5396` |
| Warning | `#f1c21b` |
| Info / typo | `#33b1ff` |

## Structure
`oxocarbon.gth` is a JSON file with the four blocks Ghost IDE expects:
- `activity` - window background, status bar, navigation bar
- `editor` - syntax colors, selection, scrollbar, autocomplete, tooltips, minimap, bracket levels
- `widget` - UI widgets, FAB, tabs, menus (`imagepath` empty, `blursize` 1)
- `material3` - full Material 3 color scheme (primary / secondary / tertiary / error / surfaces)

## Apply
1. Extract this zip and open `oxocarbon.gth` in the File Manager.
2. Tap **Apply**.

## Credits
Palette inspired by: Oxocarbon (IBM Carbon palette). Recreated for Ghost IDE; not affiliated with the original authors.

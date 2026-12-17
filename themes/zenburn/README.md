# Zenburn

Low-contrast warm gray theme designed for long coding sessions without eye strain.

## Features
- Dark theme, base background `#3f3f3f`
- Foreground `#dcdccc`, comments `#7f9f7f`
- Signature colors: accent `#8cd0d3`, secondary `#f0dfaf`, tertiary `#dfaf8f`
- Complete Material 3 color system derived from the accent colors, with matching `on...` pairs for readable contrast
- Syntax colors auto-checked for readable contrast against the background

## Palette
| Role | Color |
|------|-------|
| Background | `#3f3f3f` |
| Panel / surface | `#333333` |
| Current line | `#494949` |
| Border / divider | `#565656` |
| Selection | `#5f5f5f` |
| Text | `#dcdccc` |
| Comment | `#7f9f7f` |
| Keyword | `#f0dfaf` |
| String / literal | `#cc9393` |
| Function | `#efef8f` |
| Variable | `#dcdccc` |
| Annotation | `#dfaf8f` |
| Operator | `#f0efd0` |
| HTML tag | `#dca3a3` |
| Attribute name | `#dfaf8f` |
| Attribute value | `#cc9393` |
| Error | `#cc9393` |
| Warning | `#f0dfaf` |
| Info / typo | `#8cd0d3` |

## Structure
`zenburn.gth` is a JSON file with the four blocks Ghost IDE expects:
- `activity` - window background, status bar, navigation bar
- `editor` - syntax colors, selection, scrollbar, autocomplete, tooltips, minimap, bracket levels
- `widget` - UI widgets, FAB, tabs, menus (`imagepath` empty, `blursize` 1)
- `material3` - full Material 3 color scheme (primary / secondary / tertiary / error / surfaces)

## Apply
1. Extract this zip and open `zenburn.gth` in the File Manager.
2. Tap **Apply**.

## Credits
Palette inspired by: Zenburn by Jani Nurminen. Recreated for Ghost IDE; not affiliated with the original authors.

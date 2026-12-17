# PaperColor Dark

Dark counterpart of PaperColor: neutral gray base with lime, pink and sky-blue accents.

## Features
- Dark theme, base background `#1c1c1c`
- Foreground `#d0d0d0`, comments `#808080`
- Signature colors: accent `#5fafd7`, secondary `#afd700`, tertiary `#af87d7`
- Complete Material 3 color system derived from the accent colors, with matching `on...` pairs for readable contrast
- Syntax colors auto-checked for readable contrast against the background

## Palette
| Role | Color |
|------|-------|
| Background | `#1c1c1c` |
| Panel / surface | `#121212` |
| Current line | `#262626` |
| Border / divider | `#3a3a3a` |
| Selection | `#444444` |
| Text | `#d0d0d0` |
| Comment | `#808080` |
| Keyword | `#5fafd7` |
| String / literal | `#afd700` |
| Function | `#d7af5f` |
| Variable | `#d0d0d0` |
| Annotation | `#ff8700` |
| Operator | `#5fd7d7` |
| HTML tag | `#ff5faf` |
| Attribute name | `#d7af5f` |
| Attribute value | `#afd700` |
| Error | `#ff5faf` |
| Warning | `#d7af5f` |
| Info / typo | `#5fafd7` |

## Structure
`papercolor-dark.gth` is a JSON file with the four blocks Ghost IDE expects:
- `activity` - window background, status bar, navigation bar
- `editor` - syntax colors, selection, scrollbar, autocomplete, tooltips, minimap, bracket levels
- `widget` - UI widgets, FAB, tabs, menus (`imagepath` empty, `blursize` 1)
- `material3` - full Material 3 color scheme (primary / secondary / tertiary / error / surfaces)

## Apply
1. Extract this zip and open `papercolor-dark.gth` in the File Manager.
2. Tap **Apply**.

## Credits
Palette inspired by: PaperColor by NLKNguyen. Recreated for Ghost IDE; not affiliated with the original authors.

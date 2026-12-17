# Vitesse Dark

Near-black minimal theme with muted green, clay and sage tones.

## Features
- Dark theme, base background `#121212`
- Foreground `#dbd7ca`, comments `#758575`
- Signature colors: accent `#4d9375`, secondary `#6394bf`, tertiary `#d4976c`
- Complete Material 3 color system derived from the accent colors, with matching `on...` pairs for readable contrast
- Syntax colors auto-checked for readable contrast against the background

## Palette
| Role | Color |
|------|-------|
| Background | `#121212` |
| Panel / surface | `#0c0c0c` |
| Current line | `#181818` |
| Border / divider | `#262626` |
| Selection | `#303030` |
| Text | `#dbd7ca` |
| Comment | `#758575` |
| Keyword | `#4d9375` |
| String / literal | `#c98a7d` |
| Function | `#80a665` |
| Variable | `#bd976a` |
| Annotation | `#d4976c` |
| Operator | `#cb7676` |
| HTML tag | `#4d9375` |
| Attribute name | `#bd976a` |
| Attribute value | `#c98a7d` |
| Error | `#cb7676` |
| Warning | `#e6cc77` |
| Info / typo | `#6394bf` |

## Structure
`vitesse-dark.gth` is a JSON file with the four blocks Ghost IDE expects:
- `activity` - window background, status bar, navigation bar
- `editor` - syntax colors, selection, scrollbar, autocomplete, tooltips, minimap, bracket levels
- `widget` - UI widgets, FAB, tabs, menus (`imagepath` empty, `blursize` 1)
- `material3` - full Material 3 color scheme (primary / secondary / tertiary / error / surfaces)

## Apply
1. Extract this zip and open `vitesse-dark.gth` in the File Manager.
2. Tap **Apply**.

## Credits
Palette inspired by: Vitesse Dark by Anthony Fu. Recreated for Ghost IDE; not affiliated with the original authors.

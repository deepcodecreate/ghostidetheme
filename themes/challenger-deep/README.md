# Challenger Deep

Deep-sea indigo theme with aqua, mint and lavender highlights.

## Features
- Dark theme, base background `#1e1c31`
- Foreground `#cbe3e7`, comments `#6a6890`
- Signature colors: accent `#91ddff`, secondary `#aaffe4`, tertiary `#c991e1`
- Complete Material 3 color system derived from the accent colors, with matching `on...` pairs for readable contrast
- Syntax colors auto-checked for readable contrast against the background

## Palette
| Role | Color |
|------|-------|
| Background | `#1e1c31` |
| Panel / surface | `#100e23` |
| Current line | `#26233d` |
| Border / divider | `#2f2c4a` |
| Selection | `#3b3860` |
| Text | `#cbe3e7` |
| Comment | `#6a6890` |
| Keyword | `#c991e1` |
| String / literal | `#95ffa4` |
| Function | `#91ddff` |
| Variable | `#cbe3e7` |
| Annotation | `#ffe9aa` |
| Operator | `#aaffe4` |
| HTML tag | `#ff8080` |
| Attribute name | `#ffe9aa` |
| Attribute value | `#95ffa4` |
| Error | `#ff8080` |
| Warning | `#ffe9aa` |
| Info / typo | `#65b2ff` |

## Structure
`challenger-deep.gth` is a JSON file with the four blocks Ghost IDE expects:
- `activity` - window background, status bar, navigation bar
- `editor` - syntax colors, selection, scrollbar, autocomplete, tooltips, minimap, bracket levels
- `widget` - UI widgets, FAB, tabs, menus (`imagepath` empty, `blursize` 1)
- `material3` - full Material 3 color scheme (primary / secondary / tertiary / error / surfaces)

## Apply
1. Extract this zip and open `challenger-deep.gth` in the File Manager.
2. Tap **Apply**.

## Credits
Palette inspired by: Challenger Deep by Challenger Deep Theme. Recreated for Ghost IDE; not affiliated with the original authors.

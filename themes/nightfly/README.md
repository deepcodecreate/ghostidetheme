# Nightfly

Dark midnight-blue theme with a clear, fluorescent syntax palette.

## Features
- Dark theme, base background `#011627`
- Foreground `#acb4c2`, comments `#7c8f8f`
- Signature colors: accent `#82aaff`, secondary `#21c7a8`, tertiary `#c792ea`
- Complete Material 3 color system derived from the accent colors, with matching `on...` pairs for readable contrast
- Syntax colors auto-checked for readable contrast against the background

## Palette
| Role | Color |
|------|-------|
| Background | `#011627` |
| Panel / surface | `#01111d` |
| Current line | `#092236` |
| Border / divider | `#12304a` |
| Selection | `#1d3b53` |
| Text | `#acb4c2` |
| Comment | `#7c8f8f` |
| Keyword | `#c792ea` |
| String / literal | `#ecc48d` |
| Function | `#82aaff` |
| Variable | `#acb4c2` |
| Annotation | `#e3d18a` |
| Operator | `#7fdbca` |
| HTML tag | `#ff5874` |
| Attribute name | `#a1cd5e` |
| Attribute value | `#ecc48d` |
| Error | `#fc514e` |
| Warning | `#e3d18a` |
| Info / typo | `#7fdbca` |

## Structure
`nightfly.gth` is a JSON file with the four blocks Ghost IDE expects:
- `activity` - window background, status bar, navigation bar
- `editor` - syntax colors, selection, scrollbar, autocomplete, tooltips, minimap, bracket levels
- `widget` - UI widgets, FAB, tabs, menus (`imagepath` empty, `blursize` 1)
- `material3` - full Material 3 color scheme (primary / secondary / tertiary / error / surfaces)

## Apply
1. Extract this zip and open `nightfly.gth` in the File Manager.
2. Tap **Apply**.

## Credits
Palette inspired by: Nightfly by Bluz71. Recreated for Ghost IDE; not affiliated with the original authors.

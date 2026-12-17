# Poimandres

Minimal dusk-blue theme with mint, ice-blue and pink accents.

## Features
- Dark theme, base background `#1b1e28`
- Foreground `#a6accd`, comments `#767c9d`
- Signature colors: accent `#5de4c7`, secondary `#add7ff`, tertiary `#f087bd`
- Complete Material 3 color system derived from the accent colors, with matching `on...` pairs for readable contrast
- Syntax colors auto-checked for readable contrast against the background

## Palette
| Role | Color |
|------|-------|
| Background | `#1b1e28` |
| Panel / surface | `#171922` |
| Current line | `#252b37` |
| Border / divider | `#303340` |
| Selection | `#404759` |
| Text | `#a6accd` |
| Comment | `#767c9d` |
| Keyword | `#add7ff` |
| String / literal | `#5de4c7` |
| Function | `#e4f0fb` |
| Variable | `#e4f0fb` |
| Annotation | `#fcc5e9` |
| Operator | `#89ddff` |
| HTML tag | `#5de4c7` |
| Attribute name | `#add7ff` |
| Attribute value | `#fffac2` |
| Error | `#d0679d` |
| Warning | `#fffac2` |
| Info / typo | `#89ddff` |

## Structure
`poimandres.gth` is a JSON file with the four blocks Ghost IDE expects:
- `activity` - window background, status bar, navigation bar
- `editor` - syntax colors, selection, scrollbar, autocomplete, tooltips, minimap, bracket levels
- `widget` - UI widgets, FAB, tabs, menus (`imagepath` empty, `blursize` 1)
- `material3` - full Material 3 color scheme (primary / secondary / tertiary / error / surfaces)

## Apply
1. Extract this zip and open `poimandres.gth` in the File Manager.
2. Tap **Apply**.

## Credits
Palette inspired by: Poimandres by Olaf Tomashevich (drcmda). Recreated for Ghost IDE; not affiliated with the original authors.

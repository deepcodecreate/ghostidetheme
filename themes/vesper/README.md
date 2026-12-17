# Vesper

Minimalist near-black theme with peach and mint accents on gray keywords.

## Features
- Dark theme, base background `#101010`
- Foreground `#ffffff`, comments `#8b8b8b`
- Signature colors: accent `#ffc799`, secondary `#99ffe4`, tertiary `#ff8080`
- Complete Material 3 color system derived from the accent colors, with matching `on...` pairs for readable contrast
- Syntax colors auto-checked for readable contrast against the background

## Palette
| Role | Color |
|------|-------|
| Background | `#101010` |
| Panel / surface | `#0a0a0a` |
| Current line | `#161616` |
| Border / divider | `#232323` |
| Selection | `#333333` |
| Text | `#ffffff` |
| Comment | `#8b8b8b` |
| Keyword | `#a0a0a0` |
| String / literal | `#99ffe4` |
| Function | `#ffc799` |
| Variable | `#ffffff` |
| Annotation | `#ffc799` |
| Operator | `#a0a0a0` |
| HTML tag | `#ffc799` |
| Attribute name | `#a0a0a0` |
| Attribute value | `#99ffe4` |
| Error | `#ff8080` |
| Warning | `#ffc799` |
| Info / typo | `#99ffe4` |

## Structure
`vesper.gth` is a JSON file with the four blocks Ghost IDE expects:
- `activity` - window background, status bar, navigation bar
- `editor` - syntax colors, selection, scrollbar, autocomplete, tooltips, minimap, bracket levels
- `widget` - UI widgets, FAB, tabs, menus (`imagepath` empty, `blursize` 1)
- `material3` - full Material 3 color scheme (primary / secondary / tertiary / error / surfaces)

## Apply
1. Extract this zip and open `vesper.gth` in the File Manager.
2. Tap **Apply**.

## Credits
Palette inspired by: Vesper by Raunó Raudsepp (raunofreiberg). Recreated for Ghost IDE; not affiliated with the original authors.

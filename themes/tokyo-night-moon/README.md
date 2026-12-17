# Tokyo Night Moon

The moonlit indigo variant of Tokyo Night, slightly lighter and softer than Storm.

## Features
- Dark theme, base background `#222436`
- Foreground `#c8d3f5`, comments `#636da6`
- Signature colors: accent `#82aaff`, secondary `#86e1fc`, tertiary `#c099ff`
- Complete Material 3 color system derived from the accent colors, with matching `on...` pairs for readable contrast
- Syntax colors auto-checked for readable contrast against the background

## Palette
| Role | Color |
|------|-------|
| Background | `#222436` |
| Panel / surface | `#1e2030` |
| Current line | `#2f334d` |
| Border / divider | `#3b4261` |
| Selection | `#2d3f76` |
| Text | `#c8d3f5` |
| Comment | `#636da6` |
| Keyword | `#c099ff` |
| String / literal | `#c3e88d` |
| Function | `#82aaff` |
| Variable | `#c8d3f5` |
| Annotation | `#ffc777` |
| Operator | `#89ddff` |
| HTML tag | `#ff757f` |
| Attribute name | `#ffc777` |
| Attribute value | `#c3e88d` |
| Error | `#ff757f` |
| Warning | `#ffc777` |
| Info / typo | `#4fd6be` |

## Structure
`tokyo-night-moon.gth` is a JSON file with the four blocks Ghost IDE expects:
- `activity` - window background, status bar, navigation bar
- `editor` - syntax colors, selection, scrollbar, autocomplete, tooltips, minimap, bracket levels
- `widget` - UI widgets, FAB, tabs, menus (`imagepath` empty, `blursize` 1)
- `material3` - full Material 3 color scheme (primary / secondary / tertiary / error / surfaces)

## Apply
1. Extract this zip and open `tokyo-night-moon.gth` in the File Manager.
2. Tap **Apply**.

## Credits
Palette inspired by: Tokyo Night (Moon style) by folke. Recreated for Ghost IDE; not affiliated with the original authors.

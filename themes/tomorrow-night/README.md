# Tomorrow Night

The classic balanced dark theme with soft pastel syntax colors on a neutral charcoal background.

## Features
- Dark theme, base background `#1d1f21`
- Foreground `#c5c8c6`, comments `#969896`
- Signature colors: accent `#81a2be`, secondary `#8abeb7`, tertiary `#b294bb`
- Complete Material 3 color system derived from the accent colors, with matching `on...` pairs for readable contrast
- Syntax colors auto-checked for readable contrast against the background

## Palette
| Role | Color |
|------|-------|
| Background | `#1d1f21` |
| Panel / surface | `#151718` |
| Current line | `#282a2e` |
| Border / divider | `#373b41` |
| Selection | `#424850` |
| Text | `#c5c8c6` |
| Comment | `#969896` |
| Keyword | `#b294bb` |
| String / literal | `#b5bd68` |
| Function | `#81a2be` |
| Variable | `#cc6666` |
| Annotation | `#f0c674` |
| Operator | `#8abeb7` |
| HTML tag | `#cc6666` |
| Attribute name | `#de935f` |
| Attribute value | `#b5bd68` |
| Error | `#cc6666` |
| Warning | `#f0c674` |
| Info / typo | `#8abeb7` |

## Structure
`tomorrow-night.gth` is a JSON file with the four blocks Ghost IDE expects:
- `activity` - window background, status bar, navigation bar
- `editor` - syntax colors, selection, scrollbar, autocomplete, tooltips, minimap, bracket levels
- `widget` - UI widgets, FAB, tabs, menus (`imagepath` empty, `blursize` 1)
- `material3` - full Material 3 color scheme (primary / secondary / tertiary / error / surfaces)

## Apply
1. Extract this zip and open `tomorrow-night.gth` in the File Manager.
2. Tap **Apply**.

## Credits
Palette inspired by: Tomorrow Night by Chris Kempson. Recreated for Ghost IDE; not affiliated with the original authors.

# Aura Dark

Soft purple-black theme with luminous violet, mint and pink accents.

## Features
- Dark theme, base background `#15141b`
- Foreground `#edecee`, comments `#75738a`
- Signature colors: accent `#a277ff`, secondary `#61ffca`, tertiary `#f694ff`
- Complete Material 3 color system derived from the accent colors, with matching `on...` pairs for readable contrast
- Syntax colors auto-checked for readable contrast against the background

## Palette
| Role | Color |
|------|-------|
| Background | `#15141b` |
| Panel / surface | `#0f0e14` |
| Current line | `#1c1b26` |
| Border / divider | `#29263c` |
| Selection | `#3d375e` |
| Text | `#edecee` |
| Comment | `#75738a` |
| Keyword | `#f694ff` |
| String / literal | `#61ffca` |
| Function | `#ffca85` |
| Variable | `#edecee` |
| Annotation | `#82e2ff` |
| Operator | `#a277ff` |
| HTML tag | `#a277ff` |
| Attribute name | `#f694ff` |
| Attribute value | `#61ffca` |
| Error | `#ff6767` |
| Warning | `#ffca85` |
| Info / typo | `#82e2ff` |

## Structure
`aura-dark.gth` is a JSON file with the four blocks Ghost IDE expects:
- `activity` - window background, status bar, navigation bar
- `editor` - syntax colors, selection, scrollbar, autocomplete, tooltips, minimap, bracket levels
- `widget` - UI widgets, FAB, tabs, menus (`imagepath` empty, `blursize` 1)
- `material3` - full Material 3 color scheme (primary / secondary / tertiary / error / surfaces)

## Apply
1. Extract this zip and open `aura-dark.gth` in the File Manager.
2. Tap **Apply**.

## Credits
Palette inspired by: Aura Theme by Dalton Menezes. Recreated for Ghost IDE; not affiliated with the original authors.

# Everblush

Vibrant yet calm dark theme with a teal-black base.

## Features
- Dark theme, base background `#141b1e`
- Foreground `#dadada`, comments `#5e6b6d`
- Signature colors: accent `#67b0e8`, secondary `#6cbfbf`, tertiary `#c47fd5`
- Complete Material 3 color system derived from the accent colors, with matching `on...` pairs for readable contrast
- Syntax colors auto-checked for readable contrast against the background

## Palette
| Role | Color |
|------|-------|
| Background | `#141b1e` |
| Panel / surface | `#0f1517` |
| Current line | `#1c2427` |
| Border / divider | `#2d3437` |
| Selection | `#3a4347` |
| Text | `#dadada` |
| Comment | `#5e6b6d` |
| Keyword | `#c47fd5` |
| String / literal | `#8ccf7e` |
| Function | `#67b0e8` |
| Variable | `#dadada` |
| Annotation | `#e5c76b` |
| Operator | `#6cbfbf` |
| HTML tag | `#e57474` |
| Attribute name | `#e5c76b` |
| Attribute value | `#8ccf7e` |
| Error | `#e57474` |
| Warning | `#e5c76b` |
| Info / typo | `#67b0e8` |

## Structure
`everblush.gth` is a JSON file with the four blocks Ghost IDE expects:
- `activity` - window background, status bar, navigation bar
- `editor` - syntax colors, selection, scrollbar, autocomplete, tooltips, minimap, bracket levels
- `widget` - UI widgets, FAB, tabs, menus (`imagepath` empty, `blursize` 1)
- `material3` - full Material 3 color scheme (primary / secondary / tertiary / error / surfaces)

## Apply
1. Extract this zip and open `everblush.gth` in the File Manager.
2. Tap **Apply**.

## Credits
Palette inspired by: Everblush by Everblush Org. Recreated for Ghost IDE; not affiliated with the original authors.

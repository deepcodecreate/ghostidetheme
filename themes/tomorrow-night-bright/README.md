# Tomorrow Night Bright

Pure black AMOLED-friendly variant of Tomorrow Night with vivid syntax colors.

## Features
- Dark theme, base background `#000000`
- Foreground `#eaeaea`, comments `#969896`
- Signature colors: accent `#7aa6da`, secondary `#70c0b1`, tertiary `#c397d8`
- Complete Material 3 color system derived from the accent colors, with matching `on...` pairs for readable contrast
- Syntax colors auto-checked for readable contrast against the background

## Palette
| Role | Color |
|------|-------|
| Background | `#000000` |
| Panel / surface | `#000000` |
| Current line | `#1a1a1a` |
| Border / divider | `#2a2a2a` |
| Selection | `#424242` |
| Text | `#eaeaea` |
| Comment | `#969896` |
| Keyword | `#c397d8` |
| String / literal | `#b9ca4a` |
| Function | `#7aa6da` |
| Variable | `#d54e53` |
| Annotation | `#e7c547` |
| Operator | `#70c0b1` |
| HTML tag | `#d54e53` |
| Attribute name | `#e78c45` |
| Attribute value | `#b9ca4a` |
| Error | `#d54e53` |
| Warning | `#e7c547` |
| Info / typo | `#70c0b1` |

## Structure
`tomorrow-night-bright.gth` is a JSON file with the four blocks Ghost IDE expects:
- `activity` - window background, status bar, navigation bar
- `editor` - syntax colors, selection, scrollbar, autocomplete, tooltips, minimap, bracket levels
- `widget` - UI widgets, FAB, tabs, menus (`imagepath` empty, `blursize` 1)
- `material3` - full Material 3 color scheme (primary / secondary / tertiary / error / surfaces)

## Apply
1. Extract this zip and open `tomorrow-night-bright.gth` in the File Manager.
2. Tap **Apply**.

## Credits
Palette inspired by: Tomorrow Night Bright by Chris Kempson. Recreated for Ghost IDE; not affiliated with the original authors.

# Tomorrow Night Blue

Deep navy variant of Tomorrow Night with bright pastel highlights.

## Features
- Dark theme, base background `#002451`
- Foreground `#ffffff`, comments `#7285b7`
- Signature colors: accent `#bbdaff`, secondary `#99ffff`, tertiary `#ebbbff`
- Complete Material 3 color system derived from the accent colors, with matching `on...` pairs for readable contrast
- Syntax colors auto-checked for readable contrast against the background

## Palette
| Role | Color |
|------|-------|
| Background | `#002451` |
| Panel / surface | `#001a3d` |
| Current line | `#00346e` |
| Border / divider | `#003f8e` |
| Selection | `#003f8e` |
| Text | `#ffffff` |
| Comment | `#7285b7` |
| Keyword | `#ebbbff` |
| String / literal | `#d1f1a9` |
| Function | `#bbdaff` |
| Variable | `#ff9da4` |
| Annotation | `#ffeead` |
| Operator | `#99ffff` |
| HTML tag | `#ff9da4` |
| Attribute name | `#ffc58f` |
| Attribute value | `#d1f1a9` |
| Error | `#ff9da4` |
| Warning | `#ffeead` |
| Info / typo | `#99ffff` |

## Structure
`tomorrow-night-blue.gth` is a JSON file with the four blocks Ghost IDE expects:
- `activity` - window background, status bar, navigation bar
- `editor` - syntax colors, selection, scrollbar, autocomplete, tooltips, minimap, bracket levels
- `widget` - UI widgets, FAB, tabs, menus (`imagepath` empty, `blursize` 1)
- `material3` - full Material 3 color scheme (primary / secondary / tertiary / error / surfaces)

## Apply
1. Extract this zip and open `tomorrow-night-blue.gth` in the File Manager.
2. Tap **Apply**.

## Credits
Palette inspired by: Tomorrow Night Blue by Chris Kempson. Recreated for Ghost IDE; not affiliated with the original authors.

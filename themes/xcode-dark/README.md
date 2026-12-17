# Xcode Dark

Familiar Xcode dark look: pink keywords, coral strings and cyan declarations.

## Features
- Dark theme, base background `#1f1f24`
- Foreground `#dfdfe0`, comments `#6c7986`
- Signature colors: accent `#64a8ff`, secondary `#fc5fa3`, tertiary `#d0bf69`
- Complete Material 3 color system derived from the accent colors, with matching `on...` pairs for readable contrast
- Syntax colors auto-checked for readable contrast against the background

## Palette
| Role | Color |
|------|-------|
| Background | `#1f1f24` |
| Panel / surface | `#18181c` |
| Current line | `#2a2b30` |
| Border / divider | `#3a3b40` |
| Selection | `#515b70` |
| Text | `#dfdfe0` |
| Comment | `#6c7986` |
| Keyword | `#fc5fa3` |
| String / literal | `#fc6a5d` |
| Function | `#4eb0cc` |
| Variable | `#dfdfe0` |
| Annotation | `#cc9768` |
| Operator | `#dfdfe0` |
| HTML tag | `#fc5fa3` |
| Attribute name | `#cc9768` |
| Attribute value | `#fc6a5d` |
| Error | `#ff453a` |
| Warning | `#d0bf69` |
| Info / typo | `#5dd8ff` |

## Structure
`xcode-dark.gth` is a JSON file with the four blocks Ghost IDE expects:
- `activity` - window background, status bar, navigation bar
- `editor` - syntax colors, selection, scrollbar, autocomplete, tooltips, minimap, bracket levels
- `widget` - UI widgets, FAB, tabs, menus (`imagepath` empty, `blursize` 1)
- `material3` - full Material 3 color scheme (primary / secondary / tertiary / error / surfaces)

## Apply
1. Extract this zip and open `xcode-dark.gth` in the File Manager.
2. Tap **Apply**.

## Credits
Palette inspired by: Xcode Default (Dark) color scheme by Apple. Recreated for Ghost IDE; not affiliated with the original authors.

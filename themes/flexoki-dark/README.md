# Flexoki Dark

Inky, warm dark theme with paper-like neutrals and balanced hues.

## Features
- Dark theme, base background `#100f0f`
- Foreground `#cecdc3`, comments `#6f6e69`
- Signature colors: accent `#da702c`, secondary `#4385be`, tertiary `#8b7ec8`
- Complete Material 3 color system derived from the accent colors, with matching `on...` pairs for readable contrast
- Syntax colors auto-checked for readable contrast against the background

## Palette
| Role | Color |
|------|-------|
| Background | `#100f0f` |
| Panel / surface | `#0a0a09` |
| Current line | `#1c1b1a` |
| Border / divider | `#282726` |
| Selection | `#343331` |
| Text | `#cecdc3` |
| Comment | `#6f6e69` |
| Keyword | `#879a39` |
| String / literal | `#3aa99f` |
| Function | `#da702c` |
| Variable | `#4385be` |
| Annotation | `#d0a215` |
| Operator | `#b7b5ac` |
| HTML tag | `#4385be` |
| Attribute name | `#d0a215` |
| Attribute value | `#3aa99f` |
| Error | `#d14d41` |
| Warning | `#d0a215` |
| Info / typo | `#4385be` |

## Structure
`flexoki-dark.gth` is a JSON file with the four blocks Ghost IDE expects:
- `activity` - window background, status bar, navigation bar
- `editor` - syntax colors, selection, scrollbar, autocomplete, tooltips, minimap, bracket levels
- `widget` - UI widgets, FAB, tabs, menus (`imagepath` empty, `blursize` 1)
- `material3` - full Material 3 color scheme (primary / secondary / tertiary / error / surfaces)

## Apply
1. Extract this zip and open `flexoki-dark.gth` in the File Manager.
2. Tap **Apply**.

## Credits
Palette inspired by: Flexoki by Steph Ango. Recreated for Ghost IDE; not affiliated with the original authors.

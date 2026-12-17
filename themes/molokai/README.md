# Molokai

Darker, more contrasty take on Monokai with a deep neutral background.

## Features
- Dark theme, base background `#1b1d1e`
- Foreground `#f8f8f2`, comments `#7e8e91`
- Signature colors: accent `#66d9ef`, secondary `#a6e22e`, tertiary `#f92672`
- Complete Material 3 color system derived from the accent colors, with matching `on...` pairs for readable contrast
- Syntax colors auto-checked for readable contrast against the background

## Palette
| Role | Color |
|------|-------|
| Background | `#1b1d1e` |
| Panel / surface | `#131415` |
| Current line | `#293739` |
| Border / divider | `#35393b` |
| Selection | `#403d3d` |
| Text | `#f8f8f2` |
| Comment | `#7e8e91` |
| Keyword | `#f92672` |
| String / literal | `#e6db74` |
| Function | `#a6e22e` |
| Variable | `#f8f8f2` |
| Annotation | `#66d9ef` |
| Operator | `#f92672` |
| HTML tag | `#f92672` |
| Attribute name | `#a6e22e` |
| Attribute value | `#e6db74` |
| Error | `#f92672` |
| Warning | `#fd971f` |
| Info / typo | `#66d9ef` |

## Structure
`molokai.gth` is a JSON file with the four blocks Ghost IDE expects:
- `activity` - window background, status bar, navigation bar
- `editor` - syntax colors, selection, scrollbar, autocomplete, tooltips, minimap, bracket levels
- `widget` - UI widgets, FAB, tabs, menus (`imagepath` empty, `blursize` 1)
- `material3` - full Material 3 color scheme (primary / secondary / tertiary / error / surfaces)

## Apply
1. Extract this zip and open `molokai.gth` in the File Manager.
2. Tap **Apply**.

## Credits
Palette inspired by: Molokai by Tomas Restrepo (Monokai port). Recreated for Ghost IDE; not affiliated with the original authors.

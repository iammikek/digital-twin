<!-- Source: PHP Documentation, php/doc-en, reference/misc/ini.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Runtime Configuration

| Name | Default | Changeable | Changelog |
|----|----|----|----|
| [ignore_user_abort](#ini.ignore-user-abort) | "0" | `INI_ALL` |  |
| [highlight.string](#ini.syntax-highlighting) | "#DD0000" | `INI_ALL` |  |
| [highlight.comment](#ini.syntax-highlighting) | "#FF8000" | `INI_ALL` |  |
| [highlight.keyword](#ini.syntax-highlighting) | "#007700" | `INI_ALL` |  |
| [highlight.default](#ini.syntax-highlighting) | "#0000BB" | `INI_ALL` |  |
| [highlight.html](#ini.syntax-highlighting) | "#000000" | `INI_ALL` |  |
| [browscap](#ini.browscap) | NULL | `INI_SYSTEM` |  |

Misc. Configuration Options

`ignore_user_abort` `bool`  
`false` by default. If changed to `true` scripts will not be terminated after a client has aborted their connection.

See also `ignore_user_abort`.

`highlight.bg` `string`; `highlight.comment` `string`; `highlight.default` `string`; `highlight.html` `string`; `highlight.keyword` `string`; `highlight.string` `string`  
Colors for Syntax Highlighting mode. Anything that's acceptable in \<font color="??????"\> would work.

`browscap` `string`  
Name (e.g.: `browscap.ini`) and location of browser capabilities file. See also `get_browser`.

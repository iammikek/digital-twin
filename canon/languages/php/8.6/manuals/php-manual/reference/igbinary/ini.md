<!-- Source: PHP Documentation, php/doc-en, reference/igbinary/ini.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Runtime Configuration

| Name | Default | Changeable | Changelog |
|----|----|----|----|
| [igbinary.compact_strings](#ini.igbinary.compact-strings) | 1 | `INI_ALL` |  |

Igbinary Configure Options

| Name | Default | Changeable | Changelog |
|----|----|----|----|
| [session.save_handler](#ini.igbinary.save-handler) | "files" | `INI_ALL` |  |

Session Configuration Options Affecting Igbinary Behavior

`igbinary.compact_strings` `bool`  
Enable or disable compacting of duplicate strings. The default is On.

`session.save_handler` `string`  
Igbinary is used as session handler by setting this value to `igbinary`.

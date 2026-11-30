<!-- Source: PHP Documentation, php/doc-en, reference/phpdbg/ini.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Runtime Configuration

| Name                            | Default | Changeable | Changelog               |
|---------------------------------|---------|------------|-------------------------|
| [phpdbg.eol](#ini.phpdbg.eol)   | 2       | `INI_ALL`  | Removed as of PHP 8.1.0 |
| [phpdbg.path](#ini.phpdbg.path) |         | 6          | Removed as of PHP 8.1.0 |

phpdbg Configure Options

`phpdbg.eol` `mixed`  
The kind of line ending to use for output. For setting the value, one of the string aliases must be used.

| `int` Value | `string` Alias               |
|-------------|------------------------------|
| `0`         | `CRLF`, `crlf`, `DOS`, `dos` |
| `1`         | `LF`, `lf`, `UNIX`, `unix`   |
| `2`         | `CR`, `cr`, `MAC`, `mac`     |

`phpdbg.path` `string`

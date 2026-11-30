<!-- Source: PHP Documentation, php/doc-en, reference/sqlite3/ini.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Runtime Configuration

| Name | Default | Changeable | Changelog |
|----|----|----|----|
| [sqlite3.extension_dir](#ini.sqlite3.extension-dir) | "" | `INI_SYSTEM` |  |
| [sqlite3.defensive](#ini.sqlite3.defensive) | 1 | `INI_USER` | Available as of PHP 7.2.17 and 7.3.4 for libsqlite ≥ 3.26.0. Prior to PHP 8.2.0 this setting was changeable only as `INI_SYSTEM`. |

SQLite3 Configure Options

`sqlite3.extension_dir` `string`  
Path to the directory where the loadable extensions for SQLite reside.

`sqlite3.defensive` `bool`  
When the defensive flag is enabled, language features that allow ordinary SQL to deliberately corrupt the database file are disabled. This forbids writing directly to the schema, shadow tables (eg. FTS data tables), or the sqlite_dbpage virtual table. This `php.ini` setting is only effective for libsqlite ≥ 3.26.0.

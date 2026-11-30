<!-- Source: PHP Documentation, php/doc-en, reference/pgsql/ini.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Runtime Configuration

| Name | Default | Changeable | Changelog |
|----|----|----|----|
| [pgsql.allow_persistent](#ini.pgsql.allow-persistent) | "1" | `INI_SYSTEM` |  |
| [pgsql.max_persistent](#ini.pgsql.max-persistent) | "-1" | `INI_SYSTEM` |  |
| [pgsql.max_links](#ini.pgsql.max-links) | "-1" | `INI_SYSTEM` |  |
| [pgsql.auto_reset_persistent](#ini.pgsql.auto-reset-persistent) | "0" | `INI_SYSTEM` |  |
| [pgsql.ignore_notice](#ini.pgsql.ignore-notice) | "0" | `INI_ALL` |  |
| [pgsql.log_notice](#ini.pgsql.log-notice) | "0" | `INI_ALL` |  |

PostgreSQL configuration options

`pgsql.allow_persistent` `bool`  
Whether to allow persistent Postgres connections.

`pgsql.max_persistent` `int`  
The maximum number of persistent Postgres connections per process.

`pgsql.max_links` `int`  
The maximum number of Postgres connections per process, including persistent connections.

`pgsql.auto_reset_persistent` `int`  
Detect broken persistent links with `pg_pconnect`. Needs a little overhead.

`pgsql.ignore_notice` `int`  
Whether or not to ignore PostgreSQL backend notices.

`pgsql.log_notice` `int`  
Whether or not to log PostgreSQL backends notice messages. The PHP directive [ pgsql.ignore_notice](#ini.pgsql.ignore-notice) must be off in order to log notice messages.

<!-- Source: PHP Documentation, php/doc-en, reference/ibase/ini.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Runtime Configuration

| Name | Default | Changeable | Changelog |
|----|----|----|----|
| [ibase.allow_persistent](#ini.ibase.allow-persistent) | "1" | `INI_SYSTEM` |  |
| [ibase.max_persistent](#ini.ibase.max-persistent) | "-1" | `INI_SYSTEM` |  |
| [ibase.max_links](#ini.ibase.max-links) | "-1" | `INI_SYSTEM` |  |
| [ibase.default_db](#ini.ibase.default-db) | NULL | `INI_SYSTEM` |  |
| [ibase.default_user](#ini.ibase.default-user) | NULL | `INI_ALL` |  |
| [ibase.default_password](#ini.ibase.default-password) | NULL | `INI_ALL` |  |
| [ibase.default_charset](#ini.ibase.default-charset) | NULL | `INI_ALL` |  |
| [ibase.timestampformat](#ini.ibase.timestampformat) | "%Y-%m-%d %H:%M:%S" | `INI_ALL` |  |
| [ibase.dateformat](#ini.ibase.dateformat) | "%Y-%m-%d" | `INI_ALL` |  |
| [ibase.timeformat](#ini.ibase.timeformat) | "%H:%M:%S" | `INI_ALL` |  |

InterBase configuration options

`ibase.allow_persistent` `bool`  
Whether to allow [persistent connections](#features.persistent-connections) to Firebird/InterBase.

`ibase.max_persistent` `int`  
The maximum number of persistent Firebird/InterBase connections per process. New connections created with ibase_pconnect() will be non-persistent if this number would be exceeded.

`ibase.max_links` `int`  
The maximum number of Firebird/InterBase connections per process, including persistent connections.

`ibase.default_db` `string`  
The default database to connect to when ibase\_\[p\]connect() is called without specifying a database name. If this value is set and SQL safe mode is enabled, no other connections than to this database will be allowed.

`ibase.default_user` `string`  
The user name to use when connecting to a database if no user name is specified.

`ibase.default_password` `string`  
The password to use when connecting to a database if no password is specified.

`ibase.default_charset` `string`  
The character set to use when connecting to a database if no character set is specified.

`ibase.timestampformat` `string`  

`ibase.dateformat` `string`  

`ibase.timeformat` `string`  
These directives are used to set the date and time formats that are used when returning dates and times from a result set, or when binding arguments to date and time parameters.

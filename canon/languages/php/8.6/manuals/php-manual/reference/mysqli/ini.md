<!-- Source: PHP Documentation, php/doc-en, reference/mysqli/ini.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Runtime Configuration

| Name | Default | Changeable | Changelog |
|----|----|----|----|
| [mysqli.allow_local_infile](#ini.mysqli.allow-local-infile) | "0" | `INI_SYSTEM` | Before PHP 7.2.16 and 7.3.3 the default was "1". |
| [mysqli.local_infile_directory](#ini.mysqli.local-infile-directory) |  | `INI_SYSTEM` | Available as of PHP 8.1.0. |
| [mysqli.allow_persistent](#ini.mysqli.allow-persistent) | "1" | `INI_SYSTEM` |  |
| [mysqli.max_persistent](#ini.mysqli.max-persistent) | "-1" | `INI_SYSTEM` |  |
| [mysqli.max_links](#ini.mysqli.max-links) | "-1" | `INI_SYSTEM` |  |
| [mysqli.default_port](#ini.mysqli.default-port) | "3306" | `INI_ALL` |  |
| [mysqli.default_socket](#ini.mysqli.default-socket) | NULL | `INI_ALL` |  |
| [mysqli.default_host](#ini.mysqli.default-host) | NULL | `INI_ALL` |  |
| [mysqli.default_user](#ini.mysqli.default-user) | NULL | `INI_ALL` |  |
| [mysqli.default_pw](#ini.mysqli.default-pw) | NULL | `INI_ALL` |  |
| [mysqli.reconnect](#ini.mysqli.reconnect) | "0" | `INI_SYSTEM` | Removed as of PHP 8.2.0 |
| [mysqli.rollback_on_cached_plink](#ini.mysqli.rollback-on-cached-plink) | "0" | `INI_SYSTEM` |  |

MySQLi Configuration Options {#mysqli.configuration.options}

For further details and definitions of the preceding INI\_\* constants, see the chapter on [configuration changes](#configuration.changes).

`mysqli.allow_local_infile` `bool`  
Allow accessing, from PHP's perspective, local files with LOAD DATA statements

`mysqli.local_infile_directory` `string`  
Allows restricting LOCAL DATA loading to files located in this designated directory.

`mysqli.allow_persistent` `bool`  
Enable the ability to create persistent connections using `mysqli_connect`.

`mysqli.max_persistent` `int`  
The maximum number of persistent connections that can be made. Set to 0 for unlimited.

`mysqli.max_links` `int`  
The maximum number of connections per process.

`mysqli.default_port` `int`  
The default TCP port number to use when connecting to the database server if no other port is specified. If no default is specified, the port will be obtained from the `MYSQL_TCP_PORT` environment variable, the `mysql-tcp` entry in `/etc/services` or the compile-time `MYSQL_PORT` constant, in that order. Win32 will only use the `MYSQL_PORT` constant.

`mysqli.default_socket` `string`  
The default socket name to use when connecting to a local database server if no other socket name is specified.

`mysqli.default_host` `string`  
The default server host to use when connecting to the database server if no other host is specified.

`mysqli.default_user` `string`  
The default user name to use when connecting to the database server if no other name is specified.

`mysqli.default_pw` `string`  
The default password to use when connecting to the database server if no other password is specified.

`mysqli.reconnect` `int`  
Automatically reconnect if the connection was lost.

> [!NOTE]
> This `php.ini` setting had been ignored by the mysqlnd driver, and was removed as of PHP 8.2.0.

`mysqli.rollback_on_cached_plink` `bool`  
If this option is enabled, closing a persistent connection will rollback any pending transactions of this connection before it is put back into the persistent connection pool. Otherwise, pending transactions will be rolled back only when the connection is reused, or when it is actually closed.

Users cannot set `MYSQL_OPT_READ_TIMEOUT` through an API call or runtime configuration setting. Note that if it were possible there would be differences between how `libmysqlclient` and streams would interpret the value of `MYSQL_OPT_READ_TIMEOUT`.

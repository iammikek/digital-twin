<!-- Source: PHP Documentation, php/doc-en, reference/pdo_odbc/ini.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Runtime Configuration

| Name | Default | Changeable | Changelog |
|----|----|----|----|
| [pdo_odbc.connection_pooling](#ini.pdo-odbc.connection-pooling) | "strict" | `INI_ALL` |  |
| [pdo_odbc.db2_instance_name](#ini.pdo-odbc.db2-instance-name) | NULL | `INI_SYSTEM` |  |

PDO_ODBC Configuration Options

`pdo_odbc.connection_pooling` `string`  
Whether to pool ODBC connections. Can be one of `"strict"`, `"relaxed"` or `"off"` (equals to `""`). The parameter describes how strict the connection manager should be when matching connection parameters to existing pooled connections. `strict` is the recommend default, and will result in the use of cached connections only when all the connection parameters match exactly. `relaxed` will result in the use of cached connections when similar connection parameters are used. This can result in increased use of the cache, at the risk of bleeding connection information between (for example) virtual hosts.

This setting can only be changed from the `php.ini` file, and affects the entire process; any other modules loaded into the process that use the same ODBC libraries will be affected too, including the [Unified ODBC extension](#ref.uodbc).

> [!WARNING]
> `relaxed` matching should not be used on a shared server, for security reasons.

> [!TIP]
> Leave this setting at the default `strict` setting unless you have good reason to change it.

`pdo_odbc.db2_instance_name` `string`  
If you compile PDO_ODBC using the `db2` flavour, this setting sets the value of the DB2INSTANCE environment variable on Linux and UNIX operating systems to the specified name of the DB2 instance. This enables PDO_ODBC to resolve the location of the DB2 libraries and make cataloged connections to DB2 databases.

This setting can only be changed from the `php.ini` file, and affects the entire process; any other modules loaded into the process that use the same ODBC libraries will be affected too, including the [Unified ODBC extension](#ref.uodbc).

This setting has no effect on Windows.

<!-- Source: PHP Documentation, php/doc-en, reference/pdo_mysql/ini.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Runtime Configuration

| Name | Default | Changeable |
|----|----|----|
| [pdo_mysql.default_socket](#ini.pdo-mysql.default-socket) | "/tmp/mysql.sock" | `INI_SYSTEM` |
| [pdo_mysql.debug](#ini.pdo-mysql.debug) | NULL | `INI_SYSTEM` |

PDO_MYSQL Configuration Options

`pdo_mysql.default_socket` `string`  
Sets a Unix domain socket. This value can either be set at compile time if a domain socket is found at configure. This ini setting is Unix only.

`pdo_mysql.debug` `bool`  
Enables debugging for PDO_MYSQL. This setting is only available when PDO_MYSQL is compiled against mysqlnd and in PDO debug mode.

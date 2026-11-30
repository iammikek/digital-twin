<!-- Source: PHP Documentation, php/doc-en, reference/mysqli/mysqli/refresh.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mysqli::refresh

mysqli_refresh

Refreshes

# Description

    bool mysqli::refresh(int $flags)

    bool mysqli_refresh(mysqli $mysql, int $flags)

Flushes tables or caches, or resets the replication server information.

# Parameters

`flags`  
The options to refresh, using the MYSQLI_REFRESH\_\* constants as documented within the [MySQLi constants](#mysqli.constants) documentation.

See also the official [MySQL Refresh](https://dev.mysql.com/doc/c-api/8.4/en/mysql-refresh.html) documentation.

# Return Values

`true` if the refresh was a success, otherwise `false`

# Changelog

| Version | Description |
|----|----|
| 8.4.0 | Both mysqli::refresh and `mysqli_refresh` are now deprecated. Use `FLUSH` SQL commands instead. |

# See Also

`mysqli_poll`

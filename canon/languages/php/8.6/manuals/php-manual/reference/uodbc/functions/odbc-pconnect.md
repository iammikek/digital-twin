<!-- Source: PHP Documentation, php/doc-en, reference/uodbc/functions/odbc-pconnect.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

odbc_pconnect

Open a persistent database connection

# Description

    Odbc\Connection odbc_pconnect(string $dsn, [string $user = null], [string $password = null], [int $cursor_option = SQL_CUR_USE_DRIVER])

Opens a persistent database connection.

This function is much like `odbc_connect`, except that the connection is not really closed when the script has finished. Future requests for a connection with the same `dsn`, `user`, `password` combination (via `odbc_connect` and `odbc_pconnect`) can reuse the persistent connection.

# Parameters

See `odbc_connect` for details.

# Return Values

Returns an ODBC connection, .

# Changelog

| Version | Description |
|---------|-------------|

# Notes

> [!NOTE]
> Persistent connections have no effect if PHP is used as a CGI program.

# See Also

`odbc_connect`, [Persistent Database Connections](#features.persistent-connections)

<!-- Source: PHP Documentation, php/doc-en, reference/uodbc/functions/odbc-exec.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

odbc_exec

Directly execute an SQL statement

# Description

    Odbc\Result odbc_exec(Odbc\Connection $odbc, string $query)

Sends an SQL statement to the database server.

# Parameters

`odbc`  

`query`  
The SQL statement.

# Return Values

if the SQL command was executed successfully, or `false` on error.

# Changelog

| Version | Description          |
|---------|----------------------|
| 8.0.0   | `flags` was removed. |

# See Also

`odbc_prepare`, `odbc_execute`

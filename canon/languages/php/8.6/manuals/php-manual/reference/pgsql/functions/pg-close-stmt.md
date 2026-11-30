<!-- Source: PHP Documentation, php/doc-en, reference/pgsql/functions/pg-close-stmt.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

pg_close_stmt

Closes a prepared statement

# Description

    PgSql\Result pg_close_stmt(PgSql\Connection $connection, string $statement_name)

Closes a prepared statement on the server, freeing its resources and making its name available for reuse. It is an alternative to issuing a `DEALLOCATE` SQL command, which does not allow the statement name to be reused afterwards.

This function is only available if PHP has been built against libpq 17 or later.

# Parameters

`connection`  

`statement_name`  
The name of the prepared statement to close.

# Return Values

A `PgSql\Result` instance on success, or `false` on failure.

# Errors/Exceptions

Throws a ValueError if `statement_name` is empty or contains any null bytes.

# See Also

pg_prepare

pg_execute

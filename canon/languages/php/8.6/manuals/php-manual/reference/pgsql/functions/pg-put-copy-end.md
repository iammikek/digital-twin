<!-- Source: PHP Documentation, php/doc-en, reference/pgsql/functions/pg-put-copy-end.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

pg_put_copy_end

Signal the completion of a COPY operation to the server

# Description

    int pg_put_copy_end(PgSql\Connection $connection, [string $error = null])

Sends an end-of-data indication to the server during a `COPY FROM STDIN` operation.

# Parameters

`connection`  

`error`  
If not `null`, the `COPY` operation is forced to fail with the given error message.

# Return Values

Returns `1` on success, `0` if the data could not be queued (only in non-blocking mode), or `-1` on error.

# See Also

pg_put_copy_data

pg_query

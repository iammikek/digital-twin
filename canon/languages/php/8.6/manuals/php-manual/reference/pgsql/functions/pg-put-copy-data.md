<!-- Source: PHP Documentation, php/doc-en, reference/pgsql/functions/pg-put-copy-data.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

pg_put_copy_data

Send data to the server during a COPY operation

# Description

    int pg_put_copy_data(PgSql\Connection $connection, string $cmd)

Sends data to the server during a `COPY FROM STDIN` operation. A `COPY` command must have been issued via `pg_query` before calling this function.

# Parameters

`connection`  

`cmd`  
The data to send to the server. A final newline is automatically added if not present. The data must be formatted according to the `COPY` command's format.

# Return Values

Returns `1` on success, `0` if the data could not be queued (only in non-blocking mode), or `-1` on error.

# See Also

pg_put_copy_end

pg_query

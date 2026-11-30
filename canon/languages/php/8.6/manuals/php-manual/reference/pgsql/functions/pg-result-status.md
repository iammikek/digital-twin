<!-- Source: PHP Documentation, php/doc-en, reference/pgsql/functions/pg-result-status.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

pg_result_status

Get status of query result

# Description

    string pg_result_status(PgSql\Result $result, [int $mode = PGSQL_STATUS_LONG])

`pg_result_status` returns the status of the `PgSql\Result` instance, or the PostgreSQL command completion tag associated with the result

# Parameters

`result`  

`mode`  
Either `PGSQL_STATUS_LONG` to return the numeric status of the `result`, or `PGSQL_STATUS_STRING` to return the command tag of the `result`. If not specified, `PGSQL_STATUS_LONG` is the default.

# Return Values

Possible return values are `PGSQL_EMPTY_QUERY`, `PGSQL_COMMAND_OK`, `PGSQL_TUPLES_OK`, `PGSQL_TUPLES_CHUNK`, `PGSQL_COPY_OUT`, `PGSQL_COPY_IN`, `PGSQL_BAD_RESPONSE`, `PGSQL_NONFATAL_ERROR` and `PGSQL_FATAL_ERROR` if `PGSQL_STATUS_LONG` is specified. Otherwise, a `string` containing the PostgreSQL command tag is returned.

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`pg_result_status` example

</div>

```
<?php

// Connect to the database
$conn = pg_pconnect("dbname=publisher");

// Execute a COPY
$result = pg_query($conn, "COPY authors FROM STDIN;");

// Get the result status
$status = pg_result_status($result);

// Determine status
if ($status == PGSQL_COPY_IN)
   echo "Copy began.";
else
   echo "Copy failed.";
 
?>

    
```

    Copy began.

        

</div>

# See Also

`pg_connection_status`

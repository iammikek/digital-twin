<!-- Source: PHP Documentation, php/doc-en, reference/pgsql/functions/pg-last-error.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

pg_last_error

Get the last error message string of a connection

# Description

    string pg_last_error([PgSql\Connection $connection = null])

`pg_last_error` returns the last error message for a given `connection`.

Error messages may be overwritten by internal PostgreSQL (libpq) function calls. It may not return an appropriate error message if multiple errors occur inside a PostgreSQL module function.

Use `pg_result_error`, `pg_result_error_field`, `pg_result_status` and `pg_connection_status` for better error handling.

> [!NOTE]
> This function used to be called `pg_errormessage`.

# Parameters

`connection`  

# Return Values

A `string` containing the last error message on the given `connection`.

# Changelog

| Version | Description                   |
|---------|-------------------------------|
| 8.0.0   | `connection` is now nullable. |

# Examples

<div class="example">

<div class="title">

`pg_last_error` example

</div>

```
<?php
  $dbconn = pg_connect("dbname=publisher") or die("Could not connect");

  // Query that fails
  $res = pg_query($dbconn, "select * from doesnotexist");
  
  echo pg_last_error($dbconn);
?>

    
```

</div>

# See Also

`pg_result_error`, `pg_result_error_field`

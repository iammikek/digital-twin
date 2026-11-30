<!-- Source: PHP Documentation, php/doc-en, reference/pgsql/functions/pg-set-error-context-visibility.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

pg_set_error_context_visibility

Determines the visibility of the context's error messages returned by

pg_last_error

and

pg_result_error

# Description

    int pg_set_error_context_visibility(PgSql\Connection $connection, int $visibility)

Determines the visibility of the context's error messages returned by `pg_last_error` and `pg_result_error`

# Parameters

`connection`  

`visibility`  
The required visibility: `PGSQL_SHOW_CONTEXT_NEVER`, `PGSQL_SHOW_CONTEXT_ERRORS` or `PGSQL_SHOW_CONTEXT_ALWAYS`.

# Return Values

The previous visibility level: `PGSQL_SHOW_CONTEXT_NEVER`, `PGSQL_SHOW_CONTEXT_ERRORS` or `PGSQL_SHOW_CONTEXT_ALWAYS`.

# Examples

<div id="function.pg-set-error-context-visibility.example.basic" class="example">

<div class="title">

`pg_set_error_context_visibility` example

</div>

```
<?php
  $dbconn = pg_connect("dbname=publisher") or die("Could not connect");

  if (!pg_connection_busy($dbconn)) {
      pg_send_query($dbconn, "select * from doesnotexist;");
  }

  pg_set_error_context_visibility($dbconn, PGSQL_SHOW_CONTEXT_ALWAYS);
  $res1 = pg_get_result($dbconn);
  echo pg_result_error($res1);
?>

   
```

</div>

# See Also

`pg_last_error`, `pg_result_error`

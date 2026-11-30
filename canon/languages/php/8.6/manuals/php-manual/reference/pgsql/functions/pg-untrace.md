<!-- Source: PHP Documentation, php/doc-en, reference/pgsql/functions/pg-untrace.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

pg_untrace

Disable tracing of a PostgreSQL connection

# Description

    true pg_untrace([PgSql\Connection $connection = null])

Stop tracing started by `pg_trace`.

# Parameters

`connection`  

# Return Values

# Changelog

| Version | Description                   |
|---------|-------------------------------|
| 8.0.0   | `connection` is now nullable. |

# Examples

<div class="example">

<div class="title">

`pg_untrace` example

</div>

```
<?php
$pgsql_conn = pg_connect("dbname=mark host=localhost");

if ($pgsql_conn) {
   pg_trace('/tmp/trace.log', 'w', $pgsql_conn);
   pg_query("SELECT 1");
   pg_untrace($pgsql_conn);
   // Now tracing of backend communication is disabled
} else {
   print pg_last_error($pgsql_conn);
   exit;
}
?>

    
```

</div>

# See Also

`pg_trace`

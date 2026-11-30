<!-- Source: PHP Documentation, php/doc-en, reference/pgsql/functions/pg-options.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

pg_options

Get the options associated with the connection

# Description

    string pg_options([PgSql\Connection $connection = null])

`pg_options` will return a string containing the options specified on the given PostgreSQL `connection` instance.

# Parameters

`connection`  

# Return Values

A `string` containing the `connection` options.

# Changelog

| Version | Description                   |
|---------|-------------------------------|
| 8.0.0   | `connection` is now nullable. |

# Examples

<div class="example">

<div class="title">

`pg_options` example

</div>

```
<?php
   $pgsql_conn = pg_connect("dbname=mark host=localhost");
   echo pg_options($pgsql_conn);
?>

    
```

</div>

# See Also

`pg_connect`

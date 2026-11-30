<!-- Source: PHP Documentation, php/doc-en, reference/pgsql/functions/pg-port.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

pg_port

Return the port number associated with the connection

# Description

    string pg_port([PgSql\Connection $connection = null])

`pg_port` returns the port number that the given PostgreSQL `connection` instance is connected to.

# Parameters

`connection`  

# Return Values

A `string` containing the port number of the database server the `connection` is to, or empty string on error.

# Changelog

| Version | Description                   |
|---------|-------------------------------|
| 8.0.0   | `connection` is now nullable. |

# Examples

<div class="example">

<div class="title">

`pg_port` example

</div>

```
<?php
$pgsql_conn = pg_connect("dbname=mark host=localhost");

if ($pgsql_conn) {
   print "Successfully connected to port: " . pg_port($pgsql_conn) . "<br/>\n";
} else {
   print pg_last_error($pgsql_conn);
   exit;
}
?>

    
```

</div>

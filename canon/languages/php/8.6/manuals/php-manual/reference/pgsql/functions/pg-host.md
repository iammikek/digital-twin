<!-- Source: PHP Documentation, php/doc-en, reference/pgsql/functions/pg-host.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

pg_host

Returns the host name associated with the connection

# Description

    string pg_host([PgSql\Connection $connection = null])

`pg_host` returns the host name of the given PostgreSQL `connection` instance is connected to.

# Parameters

`connection`  

# Return Values

A `string` containing the name of the host the `connection` is to, or an empty string on error.

# Changelog

| Version | Description                   |
|---------|-------------------------------|
| 8.0.0   | `connection` is now nullable. |

# Examples

<div class="example">

<div class="title">

`pg_host` example

</div>

```
<?php
$pgsql_conn = pg_connect("dbname=mark host=localhost");

if ($pgsql_conn) {
   print "Successfully connected to: " . pg_host($pgsql_conn) . "<br/>\n";
} else {
   print pg_last_error($pgsql_conn);
   exit;
}
?>

    
```

</div>

# See Also

`pg_connect`, `pg_pconnect`

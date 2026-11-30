<!-- Source: PHP Documentation, php/doc-en, reference/pgsql/functions/pg-ping.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

pg_ping

Ping database connection

# Description

    bool pg_ping([PgSql\Connection $connection = null])

`pg_ping` pings a database connection and tries to reconnect it if it is broken.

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

`pg_ping` example

</div>

```
<?php 
$conn = pg_pconnect("dbname=publisher");
if (!$conn) {
  echo "An error occurred.\n";
  exit;
}

if (!pg_ping($conn))
  die("Connection is broken\n");
?>

    
```

</div>

# See Also

`pg_connection_status`, `pg_connection_reset`

<!-- Source: PHP Documentation, php/doc-en, reference/pgsql/functions/pg-connection-status.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

pg_connection_status

Get connection status

# Description

    int pg_connection_status(PgSql\Connection $connection)

`pg_connection_status` returns the status of the specified `connection`.

# Parameters

`connection`  

# Return Values

`PGSQL_CONNECTION_OK` or `PGSQL_CONNECTION_BAD`.

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`pg_connection_status` example

</div>

```
<?php
  $dbconn = pg_connect("dbname=publisher") or die("Could not connect");
  $stat = pg_connection_status($dbconn);
  if ($stat === PGSQL_CONNECTION_OK) {
      echo 'Connection status ok';
  } else {
      echo 'Connection status bad';
  }    
?>

    
```

</div>

# See Also

`pg_connection_busy`

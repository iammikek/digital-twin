<!-- Source: PHP Documentation, php/doc-en, reference/pgsql/functions/pg-connection-busy.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

pg_connection_busy

Get connection is busy or not

# Description

    bool pg_connection_busy(PgSql\Connection $connection)

`pg_connection_busy` determines whether or not a connection is busy. If it is busy, a previous query is still executing. If `pg_get_result` is used on the connection, it will be blocked.

# Parameters

`connection`  

# Return Values

Returns `true` if the connection is busy, `false` otherwise.

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`pg_connection_busy` example

</div>

```
<?php
  $dbconn = pg_connect("dbname=publisher") or die("Could not connect");
  $bs = pg_connection_busy($dbconn);
  if ($bs) {
      echo 'connection is busy';
  } else {
     echo 'connection is not busy';
  }
?>

    
```

</div>

# See Also

`pg_connection_status`, `pg_get_result`

<!-- Source: PHP Documentation, php/doc-en, reference/pgsql/functions/pg-connection-reset.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

pg_connection_reset

Reset connection (reconnect)

# Description

    bool pg_connection_reset(PgSql\Connection $connection)

`pg_connection_reset` resets the connection. It is useful for error recovery.

# Parameters

`connection`  

# Return Values

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`pg_connection_reset` example

</div>

```
<?php
  $dbconn = pg_connect("dbname=publisher") or die("Could not connect");
  $dbconn2 = pg_connection_reset($dbconn);
  if ($dbconn2) {
      echo "reset successful\n";
  } else {
      echo "reset failed\n";
  }
?>

    
```

</div>

# See Also

`pg_connect`, `pg_pconnect`, `pg_connection_status`

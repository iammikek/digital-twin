<!-- Source: PHP Documentation, php/doc-en, reference/pgsql/functions/pg-get-pid.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

pg_get_pid

Gets the backend's process ID

# Description

    int pg_get_pid(PgSql\Connection $connection)

`pg_get_pid` gets the backend's (database server process) PID. The PID is useful to determine whether or not a `NOTIFY` message received via `pg_get_notify` is sent from another process or not.

# Parameters

`connection`  

# Return Values

The backend database process ID.

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

PostgreSQL backend PID

</div>

```
<?php 
$conn = pg_pconnect("dbname=publisher");
if (!$conn) {
  echo "An error occurred.\n";
  exit;
}

// Backend process PID. Use PID with pg_get_notify()
$pid = pg_get_pid($conn);
?>

    
```

</div>

# See Also

`pg_get_notify`

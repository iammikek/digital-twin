<!-- Source: PHP Documentation, php/doc-en, reference/pgsql/functions/pg-tty.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

pg_tty

Return the TTY name associated with the connection

# Description

    string pg_tty([PgSql\Connection $connection = null])

`pg_tty` returns the TTY name that server side debugging output is sent to on the given PostgreSQL `connection` instance.

> [!NOTE]
> `pg_tty` is obsolete, since the server no longer pays attention to the TTY setting, but the function remains for backwards compatibility.

# Parameters

`connection`  

# Return Values

A `string` containing the debug TTY of the `connection`.

# Changelog

| Version | Description                   |
|---------|-------------------------------|
| 8.0.0   | `connection` is now nullable. |

# Examples

<div class="example">

<div class="title">

`pg_tty` example

</div>

```
<?php
$pgsql_conn = pg_connect("dbname=mark host=localhost");

if ($pgsql_conn) {
   print "Server debug TTY is: " . pg_tty($pgsql_conn) . "<br/>\n";
} else {
   print pg_last_error($pgsql_conn);
   exit;
}
?>

    
```

</div>

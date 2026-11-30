<!-- Source: PHP Documentation, php/doc-en, reference/pgsql/functions/pg-end-copy.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

pg_end_copy

Sync with PostgreSQL backend

# Description

    bool pg_end_copy([PgSql\Connection $connection = null])

`pg_end_copy` syncs the PostgreSQL frontend (usually a web server process) with the PostgreSQL server after doing a copy operation performed by `pg_put_line`. `pg_end_copy` must be issued, otherwise the PostgreSQL server may get out of sync with the frontend and will report an error.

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

`pg_end_copy` example

</div>

```
<?php 
  $conn = pg_pconnect("dbname=foo");
  pg_query($conn, "create table bar (a int4, b char(16), d float8)");
  pg_query($conn, "copy bar from stdin");
  pg_put_line($conn, "3\thello world\t4.5\n");
  pg_put_line($conn, "4\tgoodbye world\t7.11\n");
  pg_put_line($conn, "\\.\n");
  pg_end_copy($conn);
?>

    
```

</div>

# See Also

`pg_put_line`

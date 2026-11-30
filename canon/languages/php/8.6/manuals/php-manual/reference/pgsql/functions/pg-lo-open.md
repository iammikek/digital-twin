<!-- Source: PHP Documentation, php/doc-en, reference/pgsql/functions/pg-lo-open.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

pg_lo_open

Open a large object

# Description

    PgSql\Lob pg_lo_open(PgSql\Connection $connection, int $oid, string $mode)

`pg_lo_open` opens a large object in the database and returns an `PgSql\Lob` instance so that it can be manipulated.

> [!WARNING]
> Do not close the database connection before closing the `PgSql\Lob` instance.

To use the large object interface, it is necessary to enclose it within a transaction block.

> [!NOTE]
> This function used to be called `pg_loopen`.

# Parameters

`connection`  

`oid`  
The `OID` of the large object in the database.

`mode`  
Can be either "r" for read-only, "w" for write only or "rw" for read and write.

# Return Values

An `PgSql\Lob` instance, .

# Changelog

| Version | Description |
|----|----|
| 8.1.0 | Returns an `PgSql\Lob` instance now; previously, a `resource` was returned. |

# Examples

<div class="example">

<div class="title">

`pg_lo_open` example

</div>

```
<?php
   $database = pg_connect("dbname=jacarta");
   pg_query($database, "begin");
   $oid = pg_lo_create($database);
   echo "$oid\n";
   $handle = pg_lo_open($database, $oid, "w");
   echo "$handle\n";
   pg_lo_write($handle, "large object data");
   pg_lo_close($handle);
   pg_query($database, "commit");
?>

    
```

</div>

# See Also

`pg_lo_close`, `pg_lo_create`

<!-- Source: PHP Documentation, php/doc-en, reference/pgsql/functions/pg-lo-close.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

pg_lo_close

Close a large object

# Description

    bool pg_lo_close(PgSql\Lob $lob)

`pg_lo_close` closes a large object.

To use the large object interface, it is necessary to enclose it within a transaction block.

> [!NOTE]
> This function used to be called `pg_loclose`.

# Parameters

`lob`  

# Return Values

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`pg_lo_close` example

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

`pg_lo_open`, `pg_lo_create`, `pg_lo_import`

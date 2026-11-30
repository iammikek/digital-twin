<!-- Source: PHP Documentation, php/doc-en, reference/pgsql/functions/pg-lo-unlink.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

pg_lo_unlink

Delete a large object

# Description

    bool pg_lo_unlink(PgSql\Connection $connection, int $oid)

`pg_lo_unlink` deletes a large object with the `oid`.

To use the large object interface, it is necessary to enclose it within a transaction block.

> [!NOTE]
> This function used to be called `pg_lounlink`.

# Parameters

`connection`  

`oid`  
The `OID` of the large object in the database.

# Return Values

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`pg_lo_unlink` example

</div>

```
<?php
   // OID of the large object to delete
   $doc_oid = 189762345;
   $database = pg_connect("dbname=jacarta");
   pg_query($database, "begin");
   pg_lo_unlink($database, $doc_oid);
   pg_query($database, "commit");
?>

    
```

</div>

# See Also

`pg_lo_create`, `pg_lo_import`

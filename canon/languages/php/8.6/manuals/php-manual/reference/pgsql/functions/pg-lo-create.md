<!-- Source: PHP Documentation, php/doc-en, reference/pgsql/functions/pg-lo-create.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

pg_lo_create

Create a large object

# Description

    int pg_lo_create([PgSql\Connection $connection], [mixed $object_id])

    int pg_lo_create(mixed $object_id)

`pg_lo_create` creates a large object and returns the `OID` of the large object. PostgreSQL access modes `INV_READ` and `INV_WRITE` are not supported, the object is created always with both read and write access.

To use the large object interface, it is necessary to enclose it within a transaction block.

Instead of using the large object interface (which has no access controls and is cumbersome to use), try PostgreSQL's `bytea` column type and `pg_escape_bytea`.

> [!NOTE]
> This function used to be called `pg_locreate`.

# Parameters

`connection`  

`object_id`  
If an `object_id` is given the function will try to create a large object with this id, else a free object id is assigned by the server.

# Return Values

A large object `OID`, .

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`pg_lo_create` example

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

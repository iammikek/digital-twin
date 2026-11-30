<!-- Source: PHP Documentation, php/doc-en, reference/pgsql/functions/pg-lo-import.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

pg_lo_import

Import a large object from file

# Description

    int pg_lo_import([PgSql\Connection $connection], string $filename, [int $oid])

`pg_lo_import` creates a new large object in the database using a file on the filesystem as its data source.

To use the large object interface, it is necessary to enclose it within a transaction block.

> [!NOTE]
> This function used to be called `pg_loimport`.

# Parameters

`connection`  

`filename`  
The full path and file name of the file on the client filesystem from which to read the large object data.

`oid`  
If an `oid` is given the function will try to create a large object with this id, else a free object id is assigned by the server. The parameter relies on functionality that first appeared in PostgreSQL 8.1.

# Return Values

The `OID` of the newly created large object, .

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`pg_lo_import` example

</div>

```
<?php
   $database = pg_connect("dbname=jacarta");
   pg_query($database, "begin");
   $oid = pg_lo_import($database, '/tmp/lob.dat');
   pg_query($database, "commit");
?>

    
```

</div>

# See Also

`pg_lo_export`, `pg_lo_open`

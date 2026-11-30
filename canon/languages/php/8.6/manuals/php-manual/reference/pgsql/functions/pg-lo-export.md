<!-- Source: PHP Documentation, php/doc-en, reference/pgsql/functions/pg-lo-export.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

pg_lo_export

Export a large object to file

# Description

    bool pg_lo_export([PgSql\Connection $connection], int $oid, string $filename)

`pg_lo_export` takes a large object in a PostgreSQL database and saves its contents to a file on the local filesystem.

To use the large object interface, it is necessary to enclose it within a transaction block.

> [!NOTE]
> This function used to be called `pg_loexport`.

# Parameters

`connection`  

`oid`  
The `OID` of the large object in the database.

`filename`  
The full path and file name of the file in which to write the large object on the client filesystem.

# Return Values

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`pg_lo_export` example

</div>

```
<?php
   $database = pg_connect("dbname=jacarta");
   pg_query($database, "begin");
   $oid = pg_lo_create($database);
   $handle = pg_lo_open($database, $oid, "w");
   pg_lo_write($handle, "large object data");
   pg_lo_close($handle);
   pg_lo_export($database, $oid, '/tmp/lob.dat');
   pg_query($database, "commit");
?>

    
```

</div>

# See Also

`pg_lo_import`

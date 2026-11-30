<!-- Source: PHP Documentation, php/doc-en, reference/pgsql/functions/pg-lo-seek.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

pg_lo_seek

Seeks position within a large object

# Description

    bool pg_lo_seek(PgSql\Lob $lob, int $offset, [int $whence = SEEK_CUR])

`pg_lo_seek` seeks a position within an `PgSql\Lob` instance.

To use the large object interface, it is necessary to enclose it within a transaction block.

# Parameters

`lob`  

`offset`  
The number of bytes to seek.

`whence`  
One of the constants `PGSQL_SEEK_SET` (seek from object start), `PGSQL_SEEK_CUR` (seek from current position) or `PGSQL_SEEK_END` (seek from object end) .

# Return Values

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`pg_lo_seek` example

</div>

```
<?php
   $doc_oid = 189762345;
   $database = pg_connect("dbname=jacarta");
   pg_query($database, "begin");
   $handle = pg_lo_open($database, $doc_oid, "r");
   // Skip first 50000 bytes
   pg_lo_seek($handle, 50000, PGSQL_SEEK_SET);
   // Read the next 10000 bytes
   $data = pg_lo_read($handle, 10000);
   pg_query($database, "commit");
   echo $data;
?>

    
```

</div>

# See Also

`pg_lo_tell`

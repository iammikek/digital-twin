<!-- Source: PHP Documentation, php/doc-en, reference/pgsql/functions/pg-lo-tell.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

pg_lo_tell

Returns current seek position a of large object

# Description

    int pg_lo_tell(PgSql\Lob $lob)

`pg_lo_tell` returns the current position (offset from the beginning) of a large object.

To use the large object interface, it is necessary to enclose it within a transaction block.

# Parameters

`lob`  

# Return Values

The current seek offset (in number of bytes) from the beginning of the large object. If there is an error, the return value is negative.

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`pg_lo_tell` example

</div>

```
<?php
   $doc_oid = 189762345;
   $database = pg_connect("dbname=jacarta");
   pg_query($database, "begin");
   $handle = pg_lo_open($database, $doc_oid, "r");
   // Skip first 50000 bytes
   pg_lo_seek($handle, 50000, PGSQL_SEEK_SET);
   // See how far we've skipped
   $offset = pg_lo_tell($handle);
   echo "Seek position is: $offset";
   pg_query($database, "commit");
?>

    
```

    Seek position is: 50000

        

</div>

# See Also

`pg_lo_seek`

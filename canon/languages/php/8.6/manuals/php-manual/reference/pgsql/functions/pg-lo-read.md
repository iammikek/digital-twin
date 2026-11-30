<!-- Source: PHP Documentation, php/doc-en, reference/pgsql/functions/pg-lo-read.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

pg_lo_read

Read a large object

# Description

    string pg_lo_read(PgSql\Lob $lob, [int $length = 8192])

`pg_lo_read` reads at most `length` bytes from a large object and returns it as a `string`.

To use the large object interface, it is necessary to enclose it within a transaction block.

> [!NOTE]
> This function used to be called `pg_loread`.

# Parameters

`lob`  

`length`  
An optional maximum number of bytes to return.

# Return Values

A `string` containing `length` bytes from the large object, or `false` on error.

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`pg_lo_read` example

</div>

```
<?php
   $doc_oid = 189762345;
   $database = pg_connect("dbname=jacarta");
   pg_query($database, "begin");
   $handle = pg_lo_open($database, $doc_oid, "r");
   $data = pg_lo_read($handle, 50000);
   pg_query($database, "commit");
   echo $data;
?>

    
```

</div>

# See Also

`pg_lo_read_all`

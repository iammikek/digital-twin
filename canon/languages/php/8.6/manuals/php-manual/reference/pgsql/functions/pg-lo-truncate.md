<!-- Source: PHP Documentation, php/doc-en, reference/pgsql/functions/pg-lo-truncate.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

pg_lo_truncate

Truncates a large object

# Description

    bool pg_lo_truncate(PgSql\Lob $lob, int $size)

`pg_lo_truncate` truncates an `PgSql\Lob` instance.

To use the large object interface, it is necessary to enclose it within a transaction block.

# Parameters

`lob`  

`size`  
The number of bytes to truncate.

# Return Values

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`pg_lo_truncate` example

</div>

```
<?php
   $doc_oid = 189762345;
   $database = pg_connect("dbname=jacarta");
   pg_query($database, "begin");
   $handle = pg_lo_open($database, $doc_oid, "r");
   // Truncate to 0
   pg_lo_truncate($handle, 0);
   pg_query($database, "commit");
   echo $data;
?>

    
```

</div>

# See Also

`pg_lo_tell`

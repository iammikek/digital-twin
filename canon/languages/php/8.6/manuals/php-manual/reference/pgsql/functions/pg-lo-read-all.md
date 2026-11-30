<!-- Source: PHP Documentation, php/doc-en, reference/pgsql/functions/pg-lo-read-all.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

pg_lo_read_all

Reads an entire large object and send straight to browser

# Description

    int pg_lo_read_all(PgSql\Lob $lob)

`pg_lo_read_all` reads a large object and passes it straight through to the browser after sending all pending headers. Mainly intended for sending binary data like images or sound.

To use the large object interface, it is necessary to enclose it within a transaction block.

> [!NOTE]
> This function used to be called `pg_loreadall`.

# Parameters

`lob`  

# Return Values

Number of bytes read.

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`pg_lo_read_all` example

</div>

```
<?php
   header('Content-type: image/jpeg');
   $image_oid = 189762345;
   $database = pg_connect("dbname=jacarta");
   pg_query($database, "begin");
   $handle = pg_lo_open($database, $image_oid, "r");
   pg_lo_read_all($handle);
   pg_query($database, "commit");
?>

    
```

</div>

# See Also

`pg_lo_read`

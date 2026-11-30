<!-- Source: PHP Documentation, php/doc-en, reference/pgsql/functions/pg-num-fields.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

pg_num_fields

Returns the number of fields in a result

# Description

    int pg_num_fields(PgSql\Result $result)

`pg_num_fields` returns the number of fields (columns) in the `PgSql\Result` instance.

> [!NOTE]
> This function used to be called `pg_numfields`.

# Parameters

`result`  

# Return Values

The number of fields (columns) in the result. On error, -1 is returned.

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`pg_num_fields` example

</div>

```
<?php
$result = pg_query($conn, "SELECT 1, 2");

$num = pg_num_fields($result);

echo $num . " field(s) returned.\n";
?>

    
```

    2 field(s) returned.

        

</div>

# See Also

`pg_num_rows`, `pg_affected_rows`

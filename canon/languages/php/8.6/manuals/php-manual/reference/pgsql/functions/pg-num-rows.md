<!-- Source: PHP Documentation, php/doc-en, reference/pgsql/functions/pg-num-rows.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

pg_num_rows

Returns the number of rows in a result

# Description

    int pg_num_rows(PgSql\Result $result)

`pg_num_rows` will return the number of rows in an `PgSql\Result` instance.

> [!NOTE]
> This function used to be called `pg_numrows`.

# Parameters

`result`  

# Return Values

The number of rows in the result. On error, `-1` is returned.

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`pg_num_rows` example

</div>

```
<?php
$result = pg_query($conn, "SELECT 1");

$rows = pg_num_rows($result);

echo $rows . " row(s) returned.\n";
?>

    
```

    1 row(s) returned.

        

</div>

# See Also

`pg_num_fields`, `pg_affected_rows`

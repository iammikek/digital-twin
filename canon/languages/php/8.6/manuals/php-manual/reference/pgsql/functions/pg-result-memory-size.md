<!-- Source: PHP Documentation, php/doc-en, reference/pgsql/functions/pg-result-memory-size.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

pg_result_memory_size

Returns the amount of memory allocated for a query result

# Description

    int pg_result_memory_size(PgSql\Result $result)

Returns the amount of memory, in bytes, allocated to the specified query result `PgSql\Result` instance. This value is the same amount that would be freed by `pg_free_result`.

# Parameters

`result`  

# Return Values

Returns the memory amount in bytes.

# Examples

<div class="example">

<div class="title">

`pg_result_memory_size` example

</div>

```
<?php
$db = pg_connect("dbname=users user=me");

$res = pg_query($db, 'SELECT 1');

$size = pg_result_memory_size($res);

var_dump($size);
?>

   
```

    int(3288)

       

</div>

# See Also

pg_free_result

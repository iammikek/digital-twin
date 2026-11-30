<!-- Source: PHP Documentation, php/doc-en, reference/pgsql/functions/pg-free-result.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

pg_free_result

Free result memory

# Description

    bool pg_free_result(PgSql\Result $result)

`pg_free_result` frees the memory and data associated with the specified `PgSql\Result` instance.

This function need only be called if memory consumption during script execution is a problem. Otherwise, all result memory will be automatically freed when the script ends.

> [!NOTE]
> This function used to be called `pg_freeresult`.

# Parameters

`result`  

# Return Values

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`pg_free_result` example

</div>

```
<?php
$db = pg_connect("dbname=users user=me");

$res = pg_query($db, "SELECT 1 UNION ALL SELECT 2");

$val = pg_fetch_result($res, 1, 0);

echo "First field in the second row is: ", $val, "\n";

pg_free_result($res);
?>

    
```

    First field in the second row is: 2

        

</div>

# See Also

`pg_query`, `pg_query_params`, `pg_execute`, `pg_result_memory_size`

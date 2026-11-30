<!-- Source: PHP Documentation, php/doc-en, reference/pgsql/functions/pg-fetch-all.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

pg_fetch_all

Fetches all rows from a result as an array

# Description

    array pg_fetch_all(PgSql\Result $result, [int $mode = PGSQL_ASSOC])

`pg_fetch_all` returns an array that contains all rows (records) in the `PgSql\Result` instance.

# Parameters

`result`  

`mode`  

# Return Values

An `array` with all rows in the result. Each row is an array of field values indexed by field name.

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | `pg_fetch_all` will now return an empty `array` instead of `false` for result sets with zero rows. |
| 7.1.0 | The `mode` parameter was added. |

# Examples

<div class="example">

<div class="title">

PostgreSQL fetch all

</div>

```
     
<?php 
$conn = pg_pconnect("dbname=publisher");
if (!$conn) {
    echo "An error occurred.\n";
    exit;
}

$result = pg_query($conn, "SELECT * FROM authors");
if (!$result) {
    echo "An error occurred.\n";
    exit;
}

$arr = pg_fetch_all($result);

print_r($arr);

?>

    
```

         
    Array
    (
        [0] => Array
            (
                [id] => 1
                [name] => Fred
            )

        [1] => Array
            (
                [id] => 2
                [name] => Bob
            )

    )

        

</div>

# See Also

`pg_fetch_row`, `pg_fetch_array`, `pg_fetch_object`, `pg_fetch_result`

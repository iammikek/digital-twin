<!-- Source: PHP Documentation, php/doc-en, reference/pgsql/functions/pg-fetch-result.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

pg_fetch_result

Returns values from a result instance

# Description

    string pg_fetch_result(PgSql\Result $result, string $row, mixed $field)

    string pg_fetch_result(PgSql\Result $result, mixed $field)

`pg_fetch_result` returns the value of a particular row and field (column) in an `PgSql\Result` instance.

> [!NOTE]
> This function used to be called `pg_result`.

# Parameters

`result`  

`row`  
Row number in result to fetch. Rows are numbered from 0 upwards. If omitted, next row is fetched.

`field`  
A `string` representing the name of the field (column) to fetch, otherwise an `int` representing the field number to fetch. Fields are numbered from 0 upwards.

# Return Values

Boolean is returned as "t" or "f". All other types, including arrays are returned as strings formatted in the same default PostgreSQL manner that you would see in the `psql` program. Database `NULL` values are returned as `null`.

`false` is returned if `row` exceeds the number of rows in the set, or on any other error.

# Changelog

| Version | Description |
|----|----|
| 8.4.0 | The two argument signature of `pg_fetch_result` (`result`, `field`) is now deprecated. Use the three argument signature with `row` set to `null` instead. |
| 8.3.0 | `row` is now nullable. |

# Examples

<div class="example">

<div class="title">

`pg_fetch_result` example

</div>

```
<?php
$db = pg_connect("dbname=users user=me");

$res = pg_query($db, "SELECT 1 UNION ALL SELECT 2");

$val = pg_fetch_result($res, 1, 0);

echo "First field in the second row is: ", $val, "\n";
?>

    
```

    First field in the second row is: 2

        

</div>

# See Also

`pg_query`, `pg_fetch_array`

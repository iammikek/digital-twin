<!-- Source: PHP Documentation, php/doc-en, reference/pgsql/functions/pg-fetch-assoc.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

pg_fetch_assoc

Fetch a row as an associative array

# Description

    array pg_fetch_assoc(PgSql\Result $result, [int $row = null])

`pg_fetch_assoc` returns an associative array that corresponds to the fetched row (records).

`pg_fetch_assoc` is equivalent to calling `pg_fetch_array` with `PGSQL_ASSOC` as the optional third parameter. It only returns an associative array. If you need the numeric indices, use `pg_fetch_row`.

`pg_fetch_assoc` is NOT significantly slower than using `pg_fetch_row`, and is significantly easier to use.

# Parameters

`result`  

`row`  
Row number in result to fetch. Rows are numbered from 0 upwards. If omitted or `null`, the next row is fetched.

# Return Values

An `array` indexed associatively (by field name). Each value in the `array` is represented as a `string`. Database `NULL` values are returned as `null`.

`false` is returned if `row` exceeds the number of rows in the set, there are no more rows, or on any other error.

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`pg_fetch_assoc` example

</div>

```
<?php 
$conn = pg_connect("dbname=publisher");
if (!$conn) {
  echo "An error occurred.\n";
  exit;
}

$result = pg_query($conn, "SELECT id, author, email FROM authors");
if (!$result) {
  echo "An error occurred.\n";
  exit;
}

while ($row = pg_fetch_assoc($result)) {
  echo $row['id'];
  echo $row['author'];
  echo $row['email'];
}
?>

    
```

</div>

# See Also

`pg_fetch_row`, `pg_fetch_array`, `pg_fetch_object`, `pg_fetch_result`

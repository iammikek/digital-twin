<!-- Source: PHP Documentation, php/doc-en, reference/pgsql/functions/pg-fetch-row.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

pg_fetch_row

Get a row as an enumerated array

# Description

    array pg_fetch_row(PgSql\Result $result, [int $row = null], [int $mode = PGSQL_NUM])

`pg_fetch_row` fetches one row of data from the result associated with the specified `result` instance.

# Parameters

`result`  

`row`  
Row number in result to fetch. Rows are numbered from 0 upwards. If omitted or `null`, the next row is fetched.

`mode`  

# Return Values

An `array`, indexed from 0 upwards, with each value represented as a `string`. Database `NULL` values are returned as `null`.

`false` is returned if `row` exceeds the number of rows in the set, there are no more rows, or on any other error.

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`pg_fetch_row` example

</div>

```
<?php

$conn = pg_pconnect("dbname=publisher");
if (!$conn) {
  echo "An error occurred.\n";
  exit;
}

$result = pg_query($conn, "SELECT author, email FROM authors");
if (!$result) {
  echo "An error occurred.\n";
  exit;
}

while ($row = pg_fetch_row($result)) {
  echo "Author: $row[0]  E-mail: $row[1]";
  echo "<br />\n";
}
 
?>

    
```

</div>

# See Also

`pg_query`, `pg_fetch_array`, `pg_fetch_object`, `pg_fetch_result`

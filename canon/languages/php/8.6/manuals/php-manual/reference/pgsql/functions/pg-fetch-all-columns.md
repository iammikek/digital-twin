<!-- Source: PHP Documentation, php/doc-en, reference/pgsql/functions/pg-fetch-all-columns.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

pg_fetch_all_columns

Fetches all rows in a particular result column as an array

# Description

    array pg_fetch_all_columns(PgSql\Result $result, [int $field = 0])

`pg_fetch_all_columns` returns an array that contains all rows (records) in a particular column of the `PgSql\Result` instance.

# Parameters

`result`  

`field`  
Column number. Defaults to the first column if not specified.

# Return Values

An `array` with all values in the result column.

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`pg_fetch_all_columns` example

</div>

```
<?php 
$conn = pg_pconnect("dbname=publisher");
if (!$conn) {
  echo "An error occurred.\n";
  exit;
}

$result = pg_query($conn, "SELECT title, name, address FROM authors");
if (!$result) {
  echo "An error occurred.\n";
  exit;
}

// Get an array of all author names
$arr = pg_fetch_all_columns($result, 1);

var_dump($arr);

?>

    
```

</div>

# See Also

`pg_fetch_all`

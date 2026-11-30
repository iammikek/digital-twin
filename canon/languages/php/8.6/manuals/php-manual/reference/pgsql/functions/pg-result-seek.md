<!-- Source: PHP Documentation, php/doc-en, reference/pgsql/functions/pg-result-seek.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

pg_result_seek

Set internal row offset in result instance

# Description

    bool pg_result_seek(PgSql\Result $result, int $row)

`pg_result_seek` sets the internal row offset in the `result` instance.

# Parameters

`result`  

`row`  
Row to move the internal offset to in the `PgSql\Result` instance. Rows are numbered starting from zero.

# Return Values

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`pg_result_seek` example

</div>

```
<?php

// Connect to the database
$conn = pg_pconnect("dbname=publisher");

// Execute a query
$result = pg_query($conn, "SELECT author, email FROM authors");

// Seek to the 3rd row (assuming there are 3 rows)
pg_result_seek($result, 2);

// Fetch the 3rd row
$row = pg_fetch_row($result);
 
?>

    
```

</div>

# See Also

`pg_fetch_row`, `pg_fetch_assoc`, `pg_fetch_array`, `pg_fetch_object`, `pg_fetch_result`

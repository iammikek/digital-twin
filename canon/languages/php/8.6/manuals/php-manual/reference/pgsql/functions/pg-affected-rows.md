<!-- Source: PHP Documentation, php/doc-en, reference/pgsql/functions/pg-affected-rows.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

pg_affected_rows

Returns number of affected records (tuples)

# Description

    int pg_affected_rows(PgSql\Result $result)

`pg_affected_rows` returns the number of tuples (instances/records/rows) affected by `INSERT`, `UPDATE`, and `DELETE` queries.

The server also returns the number of SELECTed rows.

> [!NOTE]
> This function used to be called `pg_cmdtuples`.

# Parameters

`result`  

# Return Values

The number of rows affected by the query. If no tuple is affected, it will return `0`.

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`pg_affected_rows` example

</div>

```
<?php
$result = pg_query($conn, "INSERT INTO authors VALUES ('Orwell', 2002, 'Animal Farm')");

$cmdtuples = pg_affected_rows($result);

echo $cmdtuples . " tuples are affected.\n";
?>

    
```

    1 tuples are affected.

        

</div>

# See Also

`pg_query`, `pg_query_params`, `pg_execute`, `pg_num_rows`

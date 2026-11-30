<!-- Source: PHP Documentation, php/doc-en, reference/pgsql/functions/pg-copy-to.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

pg_copy_to

Copy a table to an array

# Description

    array pg_copy_to(PgSql\Connection $connection, string $table_name, [string $separator = "\t"], [string $null_as = "\\\\N"])

`pg_copy_to` copies a table to an array. It issues `COPY TO` SQL command internally to retrieve records.

# Parameters

`connection`  

`table_name`  
Name of the table from which to copy the data into `rows`.

`separator`  
The token that separates values for each field in each element of `rows`. Default is `\t`.

`null_as`  
How SQL `NULL` values are represented in the `rows`. Default is `\\N` (`"\\\\N"`).

# Return Values

An `array` with one element for each line of `COPY` data, .

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`pg_copy_to` example

</div>

```
<?php
   $db = pg_connect("dbname=publisher") or die("Could not connect");
   
   $rows = pg_copy_to($db, $table_name);
   
   pg_query($db, "DELETE FROM $table_name");
   
   pg_copy_from($db, $table_name, $rows);
?>

    
```

</div>

# See Also

`pg_copy_from`

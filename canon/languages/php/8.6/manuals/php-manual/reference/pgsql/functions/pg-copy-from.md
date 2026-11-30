<!-- Source: PHP Documentation, php/doc-en, reference/pgsql/functions/pg-copy-from.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

pg_copy_from

Insert records into a table from an array

# Description

    bool pg_copy_from(PgSql\Connection $connection, string $table_name, array $rows, [string $separator = "\t"], [string $null_as = "\\\\N"])

`pg_copy_from` inserts records into a table from `rows`. It issues a `COPY FROM` SQL command internally to insert records.

# Parameters

`connection`  

`table_name`  
Name of the table into which to copy the `rows`.

`rows`  
An `iterable` data to be copied into `table_name`. Each value in `rows` becomes a row in `table_name`. Each value in `rows` should be a delimited string of the values to insert into each field. Values should be linefeed terminated.

`separator`  
The token that separates values for each field in each element of `rows`. Default is `\t`.

`null_as`  
How SQL `NULL` values are represented in the `rows`. Default is `\\N` (`"\\\\N"`).

# Return Values

# Changelog

| Version | Description |
|----|----|
| 8.5.0 | `rows` is now of type `iterable`. Previously, it was of type `array`. |

# Examples

<div class="example">

<div class="title">

`pg_copy_from` example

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

`pg_copy_to`

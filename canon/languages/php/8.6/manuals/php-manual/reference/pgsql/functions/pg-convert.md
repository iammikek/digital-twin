<!-- Source: PHP Documentation, php/doc-en, reference/pgsql/functions/pg-convert.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

pg_convert

Convert associative array values into forms suitable for SQL statements

# Description

    array pg_convert(PgSql\Connection $connection, string $table_name, array $values, [int $flags = 0])

`pg_convert` checks and converts the values in `values` into suitable values for use in an SQL statement. Precondition for `pg_convert` is the existence of a table `table_name` which has at least as many columns as `values` has elements. The fieldnames in `table_name` must match the indices in `values` and the corresponding datatypes must be compatible. Returns an array with the converted values on success, `false` otherwise.

> [!NOTE]
> Boolean values are accepted and converted to PostgreSQL booleans. String representations of boolean values are also supported. `null` is converted to PostgreSQL NULL.

# Parameters

`connection`  

`table_name`  
Name of the table against which to convert types.

`values`  
Data to be converted.

`flags`  
Any number of `PGSQL_CONV_IGNORE_DEFAULT`, `PGSQL_CONV_FORCE_NULL` or `PGSQL_CONV_IGNORE_NOT_NULL`, combined.

# Return Values

An `array` of converted values, .

# Errors/Exceptions

A `ValueError` or `TypeError` is thrown when the value or type of field does not match properly with a PostgreSQL's type.

# Changelog

| Version | Description |
|----|----|
| 8.3.0 | Now throws a `ValueError` or `TypeError` error when the value or type of field does not match properly with a PostgreSQL's type; previously an `E_WARNING` was emitted. |

# Examples

<div class="example">

<div class="title">

`pg_convert` example

</div>

```
<?php 
  $dbconn = pg_connect('dbname=foo');
  
  $tmp = array(
      'author' => 'Joe Thackery',
      'year' => 2005,
      'title' => 'My Life, by Joe Thackery'
  );
  
  $vals = pg_convert($dbconn, 'authors', $tmp);
?>

    
```

</div>

# See Also

`pg_meta_data`, `pg_insert`, `pg_select`, `pg_update`, `pg_delete`

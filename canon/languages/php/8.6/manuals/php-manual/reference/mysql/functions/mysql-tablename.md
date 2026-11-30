<!-- Source: PHP Documentation, php/doc-en, reference/mysql/functions/mysql-tablename.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mysql_tablename

Get table name of field

> [!WARNING]
> <div data-wrapper="1" role="alternatives">
>
> SQL Query:
>
> </div>
>
> <div data-wrapper="1" role="alternatives">
>
> SHOW TABLES
>
> </div>

# Description

    string mysql_tablename(resource $result, int $i)

Retrieves the table name from a `result`.

This function is deprecated. It is preferable to use `mysql_query` to issue an SQL `SHOW TABLES [FROM db_name] [LIKE 'pattern']` statement instead.

# Parameters

`result`  
A result pointer `resource` that's returned from `mysql_list_tables`.

`i`  
The integer index (row/table number)

# Return Values

The name of the table on success.

Use the `mysql_tablename` function to traverse this result pointer, or any function for result tables, such as `mysql_fetch_array`.

# Examples

<div class="example">

<div class="title">

`mysql_tablename` example

</div>

```
<?php
mysql_connect("localhost", "mysql_user", "mysql_password");
$result = mysql_list_tables("mydb");
$num_rows = mysql_num_rows($result);
for ($i = 0; $i < $num_rows; $i++) {
    echo "Table: ", mysql_tablename($result, $i), "\n";
}

mysql_free_result($result);
?>

   
```

</div>

# Notes

> [!NOTE]
> The `mysql_num_rows` function may be used to determine the number of tables in the result pointer.

# See Also

mysql_list_tables

mysql_field_table

mysql_db_name

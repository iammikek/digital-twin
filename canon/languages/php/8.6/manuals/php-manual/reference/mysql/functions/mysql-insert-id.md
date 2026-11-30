<!-- Source: PHP Documentation, php/doc-en, reference/mysql/functions/mysql-insert-id.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mysql_insert_id

Get the ID generated in the last query

> [!WARNING]
> <div data-wrapper="1" role="alternatives">
>
> mysqli_insert_id
>
> </div>
>
> <div data-wrapper="1" role="alternatives">
>
> PDO::lastInsertId
>
> </div>

# Description

    int mysql_insert_id([resource $link_identifier = NULL])

Retrieves the ID generated for an AUTO_INCREMENT column by the previous query (usually INSERT).

# Parameters

# Return Values

The ID generated for an AUTO_INCREMENT column by the previous query on success, `0` if the previous query does not generate an AUTO_INCREMENT value, or `false` if no MySQL connection was established.

# Examples

<div class="example">

<div class="title">

`mysql_insert_id` example

</div>

```
<?php
$link = mysql_connect('localhost', 'mysql_user', 'mysql_password');
if (!$link) {
    die('Could not connect: ' . mysql_error());
}
mysql_select_db('mydb');

mysql_query("INSERT INTO mytable (product) values ('kossu')");
printf("Last inserted record has id %d\n", mysql_insert_id());
?>

   
```

</div>

# Notes

> [!CAUTION]
> `mysql_insert_id` will convert the return type of the native MySQL C API function `mysql_insert_id()` to a type of `long` (named `int` in PHP). If your AUTO_INCREMENT column has a column type of BIGINT (64 bits) the conversion may result in an incorrect value. Instead, use the internal MySQL SQL function LAST_INSERT_ID() in an SQL query. For more information about PHP's maximum integer values, please see the [integer](#language.types.integer) documentation.

> [!NOTE]
> Because `mysql_insert_id` acts on the last performed query, be sure to call `mysql_insert_id` immediately after the query that generates the value.

> [!NOTE]
> The value of the MySQL SQL function `LAST_INSERT_ID()` always contains the most recently generated AUTO_INCREMENT value, and is not reset between queries.

# See Also

mysql_query

mysql_info

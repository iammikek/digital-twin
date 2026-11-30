<!-- Source: PHP Documentation, php/doc-en, reference/mysql/functions/mysql-result.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mysql_result

Get result data

> [!WARNING]
> <div data-wrapper="1" role="alternatives">
>
> mysqli_data_seek
>
> </div>
>
> <div data-wrapper="1" role="alternatives">
>
> in conjunction with
>
> </div>
>
> <div data-wrapper="1" role="alternatives">
>
> mysqli_field_seek
>
> </div>
>
> <div data-wrapper="1" role="alternatives">
>
> and
>
> </div>
>
> <div data-wrapper="1" role="alternatives">
>
> mysqli_fetch_field
>
> </div>
>
> <div data-wrapper="1" role="alternatives">
>
> PDOStatement::fetchColumn
>
> </div>

# Description

    string mysql_result(resource $result, int $row, [mixed $field = 0])

Retrieves the contents of one cell from a MySQL result set.

When working on large result sets, you should consider using one of the functions that fetch an entire row (specified below). As these functions return the contents of multiple cells in one function call, they're MUCH quicker than `mysql_result`. Also, note that specifying a numeric offset for the field argument is much quicker than specifying a fieldname or tablename.fieldname argument.

# Parameters

`row`  
The row number from the result that's being retrieved. Row numbers start at `0`.

`field`  
The name or offset of the field being retrieved.

It can be the field's offset, the field's name, or the field's table dot field name (tablename.fieldname). If the column name has been aliased ('select foo as bar from...'), use the alias instead of the column name. If undefined, the first field is retrieved.

# Return Values

The contents of one cell from a MySQL result set on success, or `false` on failure.

# Examples

<div class="example">

<div class="title">

`mysql_result` example

</div>

```
<?php
$link = mysql_connect('localhost', 'mysql_user', 'mysql_password');
if (!$link) {
    die('Could not connect: ' . mysql_error());
}
if (!mysql_select_db('database_name')) {
    die('Could not select database: ' . mysql_error());
}
$result = mysql_query('SELECT name FROM work.employee');
if (!$result) {
    die('Could not query:' . mysql_error());
}
echo mysql_result($result, 2); // outputs third employee's name

mysql_close($link);
?>

   
```

</div>

# Notes

> [!NOTE]
> Calls to `mysql_result` should not be mixed with calls to other functions that deal with the result set.

# See Also

mysql_fetch_row

mysql_fetch_array

mysql_fetch_assoc

mysql_fetch_object

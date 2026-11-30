<!-- Source: PHP Documentation, php/doc-en, reference/mysql/functions/mysql-list-fields.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mysql_list_fields

List MySQL table fields

> [!WARNING]
> <div data-wrapper="1" role="alternatives">
>
> SQL Query:
>
> </div>
>
> <div data-wrapper="1" role="alternatives">
>
> SHOW COLUMNS FROM sometable
>
> </div>

# Description

    resource mysql_list_fields(string $database_name, string $table_name, [resource $link_identifier = NULL])

Retrieves information about the given table name.

This function is deprecated. It is preferable to use `mysql_query` to issue an SQL `SHOW COLUMNS FROM table [LIKE 'name']` statement instead.

# Parameters

`database_name`  
The name of the database that's being queried.

`table_name`  
The name of the table that's being queried.

# Return Values

A result pointer `resource` on success, or `false` on failure.

The returned result can be used with `mysql_field_flags`, `mysql_field_len`, `mysql_field_name` `mysql_field_type`.

# Examples

<div class="example">

<div class="title">

Alternate to deprecated `mysql_list_fields`

</div>

```
<?php
$result = mysql_query("SHOW COLUMNS FROM sometable");
if (!$result) {
    echo 'Could not run query: ' . mysql_error();
    exit;
}
if (mysql_num_rows($result) > 0) {
    while ($row = mysql_fetch_assoc($result)) {
        print_r($row);
    }
}
?>

   
```

    Array
    (
        [Field] => id
        [Type] => int(7)
        [Null] =>
        [Key] => PRI
        [Default] =>
        [Extra] => auto_increment
    )
    Array
    (
        [Field] => email
        [Type] => varchar(100)
        [Null] =>
        [Key] =>
        [Default] =>
        [Extra] =>
    )

       

</div>

# Notes

> [!NOTE]
> `mysql_listfields`

# See Also

mysql_field_flags

mysql_info

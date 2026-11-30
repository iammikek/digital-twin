<!-- Source: PHP Documentation, php/doc-en, reference/mysql/functions/mysql-field-name.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mysql_field_name

Get the name of the specified field in a result

> [!WARNING]
> <div data-wrapper="1" role="alternatives">
>
> mysqli_fetch_field_direct
>
> </div>
>
> <div data-wrapper="1" role="alternatives">
>
> \[name\] or \[orgname\]
>
> </div>
>
> <div data-wrapper="1" role="alternatives">
>
> PDOStatement::getColumnMeta
>
> </div>
>
> <div data-wrapper="1" role="alternatives">
>
> \[name\]
>
> </div>

# Description

    string mysql_field_name(resource $result, int $field_offset)

`mysql_field_name` returns the name of the specified field index.

# Parameters

# Return Values

The name of the specified field index on success.

# Examples

<div class="example">

<div class="title">

`mysql_field_name` example

</div>

```
<?php
/* The users table consists of three fields:
 *   user_id
 *   username
 *   password.
 */
$link = mysql_connect('localhost', 'mysql_user', 'mysql_password');
if (!$link) {
    die('Could not connect to MySQL server: ' . mysql_error());
}
$dbname = 'mydb';
$db_selected = mysql_select_db($dbname, $link);
if (!$db_selected) {
    die("Could not set $dbname: " . mysql_error());
}
$res = mysql_query('select * from users', $link);

echo mysql_field_name($res, 0) . "\n";
echo mysql_field_name($res, 2);
?>

   
```

    user_id
    password

       

</div>

# Notes

> [!NOTE]
> `mysql_fieldname`

# See Also

mysql_field_type

mysql_field_len

<!-- Source: PHP Documentation, php/doc-en, reference/mysql/functions/mysql-db-name.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mysql_db_name

Retrieves database name from the call to

mysql_list_dbs

> [!WARNING]
> <div data-wrapper="1" role="alternatives">
>
> Query:
>
> </div>
>
> <div data-wrapper="1" role="alternatives">
>
> SELECT DATABASE()
>
> </div>

# Description

    string mysql_db_name(resource $result, int $row, [mixed $field = NULL])

Retrieve the database name from a call to `mysql_list_dbs`.

# Parameters

`result`  
The result pointer from a call to `mysql_list_dbs`.

`row`  
The index into the result set.

`field`  
The field name.

# Return Values

Returns the database name on success, and `false` on failure. If `false` is returned, use `mysql_error` to determine the nature of the error.

# Examples

<div class="example">

<div class="title">

`mysql_db_name` example

</div>

```
<?php
error_reporting(E_ALL);

$link = mysql_connect('dbhost', 'username', 'password');
$db_list = mysql_list_dbs($link);

$i = 0;
$cnt = mysql_num_rows($db_list);
while ($i < $cnt) {
    echo mysql_db_name($db_list, $i) . "\n";
    $i++;
}
?>

   
```

</div>

# Notes

> [!NOTE]
> `mysql_dbname`

# See Also

mysql_list_dbs

mysql_tablename

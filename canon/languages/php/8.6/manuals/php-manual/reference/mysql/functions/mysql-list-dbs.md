<!-- Source: PHP Documentation, php/doc-en, reference/mysql/functions/mysql-list-dbs.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mysql_list_dbs

List databases available on a MySQL server

> [!WARNING]
> <div data-wrapper="1" role="alternatives">
>
> SQL Query:
>
> </div>
>
> <div data-wrapper="1" role="alternatives">
>
> SHOW DATABASES
>
> </div>

# Description

    resource mysql_list_dbs([resource $link_identifier = NULL])

Returns a result pointer containing the databases available from the current mysql daemon.

# Parameters

# Return Values

Returns a result pointer `resource` on success, or `false` on failure. Use the `mysql_tablename` function to traverse this result pointer, or any function for result tables, such as `mysql_fetch_array`.

# Examples

<div class="example">

<div class="title">

`mysql_list_dbs` example

</div>

```
<?php
// Usage without mysql_list_dbs()
$link = mysql_connect('localhost', 'mysql_user', 'mysql_password');
$res = mysql_query("SHOW DATABASES");

while ($row = mysql_fetch_assoc($res)) {
    echo $row['Database'] . "\n";
}

// Deprecated as of PHP 5.4.0
$link = mysql_connect('localhost', 'mysql_user', 'mysql_password');
$db_list = mysql_list_dbs($link);

while ($row = mysql_fetch_object($db_list)) {
     echo $row->Database . "\n";
}
?>

   
```

    database1
    database2
    database3

       

</div>

# Notes

> [!NOTE]
> `mysql_listdbs`

# See Also

mysql_db_name

mysql_select_db

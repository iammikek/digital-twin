<!-- Source: PHP Documentation, php/doc-en, reference/mysql/functions/mysql-select-db.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mysql_select_db

Select a MySQL database

> [!WARNING]
> <div data-wrapper="1" role="alternatives">
>
> mysqli_select_db
>
> </div>
>
> <div data-wrapper="1" role="alternatives">
>
> PDO::\_\_construct
>
> </div>
>
> <div data-wrapper="1" role="alternatives">
>
> (part of dsn)
>
> </div>

# Description

    bool mysql_select_db(string $database_name, [resource $link_identifier = NULL])

Sets the current active database on the server that's associated with the specified link identifier. Every subsequent call to `mysql_query` will be made on the active database.

# Parameters

`database_name`  
The name of the database that is to be selected.

# Return Values

# Examples

<div class="example">

<div class="title">

`mysql_select_db` example

</div>

```
<?php

$link = mysql_connect('localhost', 'mysql_user', 'mysql_password');
if (!$link) {
    die('Not connected : ' . mysql_error());
}

// make foo the current db
$db_selected = mysql_select_db('foo', $link);
if (!$db_selected) {
    die ('Can\'t use foo : ' . mysql_error());
}
?>

   
```

</div>

# Notes

> [!NOTE]
> `mysql_selectdb`

# See Also

mysql_connect

mysql_pconnect

mysql_query

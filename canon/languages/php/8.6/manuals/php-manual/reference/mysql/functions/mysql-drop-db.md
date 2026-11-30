<!-- Source: PHP Documentation, php/doc-en, reference/mysql/functions/mysql-drop-db.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mysql_drop_db

Drop (delete) a MySQL database

> [!WARNING]
> <div data-wrapper="1" role="alternatives">
>
> Execute a
>
> </div>
>
> <div data-wrapper="1" role="alternatives">
>
> DROP DATABASE
>
> </div>
>
> <div data-wrapper="1" role="alternatives">
>
> query
>
> </div>

# Description

    bool mysql_drop_db(string $database_name, [resource $link_identifier = NULL])

`mysql_drop_db` attempts to drop (remove) an entire database from the server associated with the specified link identifier. This function is deprecated, it is preferable to use `mysql_query` to issue an sql `DROP DATABASE` statement instead.

# Parameters

`database_name`  
The name of the database that will be deleted.

# Return Values

# Examples

<div class="example">

<div class="title">

`mysql_drop_db` alternative example

</div>

```
<?php
$link = mysql_connect('localhost', 'mysql_user', 'mysql_password');
if (!$link) {
    die('Could not connect: ' . mysql_error());
}

$sql = 'DROP DATABASE my_db';
if (mysql_query($sql, $link)) {
    echo "Database my_db was successfully dropped\n";
} else {
    echo 'Error dropping database: ' . mysql_error() . "\n";
}
?>

   
```

</div>

# Notes

> [!WARNING]
> This function will not be available if the MySQL extension was built against a MySQL 4.x client library.

> [!NOTE]
> `mysql_dropdb`

# See Also

mysql_query

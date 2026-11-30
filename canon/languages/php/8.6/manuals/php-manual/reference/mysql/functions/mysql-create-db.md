<!-- Source: PHP Documentation, php/doc-en, reference/mysql/functions/mysql-create-db.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mysql_create_db

Create a MySQL database

> [!WARNING]
> <div data-wrapper="1" role="alternatives">
>
> mysqli_query
>
> </div>
>
> <div data-wrapper="1" role="alternatives">
>
> PDO::query
>
> </div>

# Description

    bool mysql_create_db(string $database_name, [resource $link_identifier = NULL])

`mysql_create_db` attempts to create a new database on the server associated with the specified link identifier.

# Parameters

`database_name`  
The name of the database being created.

# Return Values

# Examples

<div class="example">

<div class="title">

`mysql_create_db` alternative example

</div>

The function `mysql_create_db` is deprecated. It is preferable to use `mysql_query` to issue an sql `CREATE DATABASE` statement instead.

```
<?php
$link = mysql_connect('localhost', 'mysql_user', 'mysql_password');
if (!$link) {
    die('Could not connect: ' . mysql_error());
}

$sql = 'CREATE DATABASE my_db';
if (mysql_query($sql, $link)) {
    echo "Database my_db created successfully\n";
} else {
    echo 'Error creating database: ' . mysql_error() . "\n";
}
?>

   
```

    Database my_db created successfully

       

</div>

# Notes

> [!NOTE]
> `mysql_createdb`

> [!NOTE]
> This function will not be available if the MySQL extension was built against a MySQL 4.x client library.

# See Also

mysql_query

mysql_select_db

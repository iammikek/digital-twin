<!-- Source: PHP Documentation, php/doc-en, reference/mysql/functions/mysql-list-tables.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mysql_list_tables

List tables in a MySQL database

> [!WARNING]
> <div data-wrapper="1" role="alternatives">
>
> SQL Query:
>
> </div>
>
> <div data-wrapper="1" role="alternatives">
>
> SHOW TABLES FROM dbname
>
> </div>

# Description

    resource mysql_list_tables(string $database, [resource $link_identifier = NULL])

Retrieves a list of table names from a MySQL database.

This function is deprecated. It is preferable to use `mysql_query` to issue an SQL `SHOW TABLES [FROM db_name] [LIKE 'pattern']` statement instead.

# Parameters

`database`  
The name of the database

# Return Values

A result pointer `resource` on success.

Use the `mysql_tablename` function to traverse this result pointer, or any function for result tables, such as `mysql_fetch_array`.

# Examples

<div class="example">

<div class="title">

`mysql_list_tables` alternative example

</div>

```
<?php
$dbname = 'mysql_dbname';

if (!mysql_connect('mysql_host', 'mysql_user', 'mysql_password')) {
    echo 'Could not connect to mysql';
    exit;
}

$sql = "SHOW TABLES FROM $dbname";
$result = mysql_query($sql);

if (!$result) {
    echo "DB Error, could not list tables\n";
    echo 'MySQL Error: ' . mysql_error();
    exit;
}

while ($row = mysql_fetch_row($result)) {
    echo "Table: {$row[0]}\n";
}

mysql_free_result($result);
?>

   
```

</div>

# Notes

> [!NOTE]
> `mysql_listtables`

# See Also

mysql_list_dbs

mysql_tablename

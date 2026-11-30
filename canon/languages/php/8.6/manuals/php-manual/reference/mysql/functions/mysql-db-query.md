<!-- Source: PHP Documentation, php/doc-en, reference/mysql/functions/mysql-db-query.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mysql_db_query

Selects a database and executes a query on it

> [!WARNING]
> <div data-wrapper="1" role="alternatives">
>
> mysqli_select_db
>
> </div>
>
> <div data-wrapper="1" role="alternatives">
>
> then the query
>
> </div>
>
> <div data-wrapper="1" role="alternatives">
>
> PDO::\_\_construct
>
> </div>

# Description

    resource mysql_db_query(string $database, string $query, [resource $link_identifier = NULL])

`mysql_db_query` selects a database, and executes a query on it.

# Parameters

`database`  
The name of the database that will be selected.

`query`  
The MySQL query.

Data inside the query should be [properly escaped](#function.mysql-real-escape-string).

# Return Values

Returns a positive MySQL result resource to the query result, or `false` on error. The function also returns `true`/`false` for `INSERT`/`UPDATE`/`DELETE` queries to indicate success/failure.

# Examples

<div class="example">

<div class="title">

`mysql_db_query` alternative example

</div>

```
<?php

if (!$link = mysql_connect('mysql_host', 'mysql_user', 'mysql_password')) {
    echo 'Could not connect to mysql';
    exit;
}

if (!mysql_select_db('mysql_dbname', $link)) {
    echo 'Could not select database';
    exit;
}

$sql    = 'SELECT foo FROM bar WHERE id = 42';
$result = mysql_query($sql, $link);

if (!$result) {
    echo "DB Error, could not query the database\n";
    echo 'MySQL Error: ' . mysql_error();
    exit;
}

while ($row = mysql_fetch_assoc($result)) {
    echo $row['foo'];
}

mysql_free_result($result);

?>

   
```

</div>

# Notes

> [!NOTE]
> Be aware that this function does **NOT** switch back to the database you were connected before. In other words, you can't use this function to *temporarily* run a sql query on another database, you would have to manually switch back. Users are strongly encouraged to use the `database.table` syntax in their sql queries or `mysql_select_db` instead of this function.

# See Also

mysql_query

mysql_select_db

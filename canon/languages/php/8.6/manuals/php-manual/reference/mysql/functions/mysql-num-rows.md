<!-- Source: PHP Documentation, php/doc-en, reference/mysql/functions/mysql-num-rows.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mysql_num_rows

Get number of rows in result

> [!WARNING]
> <div data-wrapper="1" role="alternatives">
>
> mysqli_num_rows
>
> </div>
>
> <div data-wrapper="1" role="alternatives">
>
> mysqli_stmt_num_rows
>
> </div>
>
> <div data-wrapper="1" role="alternatives">
>
> PDOStatement::rowCount
>
> </div>

# Description

    int mysql_num_rows(resource $result)

Retrieves the number of rows from a result set. This command is only valid for statements like SELECT or SHOW that return an actual result set. To retrieve the number of rows affected by a INSERT, UPDATE, REPLACE or DELETE query, use `mysql_affected_rows`.

# Parameters

# Return Values

The number of rows in a result set on success.

# Examples

<div class="example">

<div class="title">

`mysql_num_rows` example

</div>

```
<?php

$link = mysql_connect("localhost", "mysql_user", "mysql_password");
mysql_select_db("database", $link);

$result = mysql_query("SELECT * FROM table1", $link);
$num_rows = mysql_num_rows($result);

echo "$num_rows Rows\n";

?>

   
```

</div>

# Notes

> [!NOTE]
> If you use `mysql_unbuffered_query`, `mysql_num_rows` will not return the correct value until all the rows in the result set have been retrieved.

> [!NOTE]
> `mysql_numrows`

# See Also

mysql_affected_rows

mysql_connect

mysql_data_seek

mysql_select_db

mysql_query

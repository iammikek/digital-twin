<!-- Source: PHP Documentation, php/doc-en, reference/mysql/functions/mysql-error.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mysql_error

Returns the text of the error message from previous MySQL operation

> [!WARNING]
> <div data-wrapper="1" role="alternatives">
>
> mysqli_error
>
> </div>
>
> <div data-wrapper="1" role="alternatives">
>
> PDO::errorInfo
>
> </div>

# Description

    string mysql_error([resource $link_identifier = NULL])

Returns the error text from the last MySQL function. Errors coming back from the MySQL database backend no longer issue warnings. Instead, use `mysql_error` to retrieve the error text. Note that this function only returns the error text from the most recently executed MySQL function (not including `mysql_error` and `mysql_errno`), so if you want to use it, make sure you check the value before calling another MySQL function.

# Parameters

# Return Values

Returns the error text from the last MySQL function, or `''` (empty string) if no error occurred.

# Examples

<div class="example">

<div class="title">

`mysql_error` example

</div>

```
<?php
$link = mysql_connect("localhost", "mysql_user", "mysql_password");

mysql_select_db("nonexistentdb", $link);
echo mysql_errno($link) . ": " . mysql_error($link). "\n";

mysql_select_db("kossu", $link);
mysql_query("SELECT * FROM nonexistenttable", $link);
echo mysql_errno($link) . ": " . mysql_error($link) . "\n";
?>

   
```

    1049: Unknown database 'nonexistentdb'
    1146: Table 'kossu.nonexistenttable' doesn't exist

       

</div>

# See Also

mysql_errno

MySQL error codes

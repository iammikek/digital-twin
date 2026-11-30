<!-- Source: PHP Documentation, php/doc-en, reference/mysql/functions/mysql-errno.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mysql_errno

Returns the numerical value of the error message from previous MySQL operation

> [!WARNING]
> <div data-wrapper="1" role="alternatives">
>
> mysqli_errno
>
> </div>
>
> <div data-wrapper="1" role="alternatives">
>
> PDO::errorCode
>
> </div>

# Description

    int mysql_errno([resource $link_identifier = NULL])

Returns the error number from the last MySQL function.

Errors coming back from the MySQL database backend no longer issue warnings. Instead, use `mysql_errno` to retrieve the error code. Note that this function only returns the error code from the most recently executed MySQL function (not including `mysql_error` and `mysql_errno`), so if you want to use it, make sure you check the value before calling another MySQL function.

# Parameters

# Return Values

Returns the error number from the last MySQL function, or `0` (zero) if no error occurred.

# Examples

<div class="example">

<div class="title">

`mysql_errno` example

</div>

```
<?php
$link = mysql_connect("localhost", "mysql_user", "mysql_password");

if (!mysql_select_db("nonexistentdb", $link)) {
    echo mysql_errno($link) . ": " . mysql_error($link). "\n";
}

mysql_select_db("kossu", $link);
if (!mysql_query("SELECT * FROM nonexistenttable", $link)) {
    echo mysql_errno($link) . ": " . mysql_error($link) . "\n";
}
?>

   
```

    1049: Unknown database 'nonexistentdb'
    1146: Table 'kossu.nonexistenttable' doesn't exist

       

</div>

# See Also

mysql_error

MySQL error codes

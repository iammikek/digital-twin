<!-- Source: PHP Documentation, php/doc-en, reference/cubrid/cubridmysql/cubrid-error.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

cubrid_error

Get the error message

# Description

    string cubrid_error([resource $connection])

The `cubrid_error` function is used to get the error message that occurred during the use of CUBRID API. Usually, it gets error message when API returns false as its return value.

# Parameters

`connection`  
The CUBRID connection.

# Return Values

Error message that occurred.

# Examples

<div class="example">

<div class="title">

`cubrid_error` example

</div>

```
<?php
$con = cubrid_connect('localhost', 33000, 'demodb', 'dba', '');
$req = cubrid_execute($con, "select id, name from person");
if ($req) {
    while (list ($id, $name) = cubrid_fetch($req))
    echo $id, $name;
} else {
    echo "Error Code: ", cubrid_errno($con);
    echo "Error Message: ", cubrid_error($con);
}
?>

   
```

    Error Code: -493 Error Message: Syntax: Unknown class "person". select id, [name] from person

         

</div>

# See Also

cubrid_errno

cubrid_error_code

cubrid_error_msg

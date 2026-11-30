<!-- Source: PHP Documentation, php/doc-en, reference/cubrid/cubridmysql/cubrid-errno.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

cubrid_errno

Return the numerical value of the error message from previous CUBRID operation

# Description

    int cubrid_errno([resource $conn_identifier])

Returns the error number from the last CUBRID function.

The `cubrid_errno` function is used to get the error code of the error that occurred during the API execution. Usually, it gets the error code when API returns false as its return value.

# Parameters

`conn_identifier`  
The CUBRID connection identifier. If the connection identifier is not specified, the last connection opened by `cubrid_connect` is assumed.

# Return Values

Returns the error number from the last CUBRID function, or `0` (zero) if no error occurred.

# Examples

<div class="example">

<div class="title">

`cubrid_errno` example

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

cubrid_error

cubrid_error_code

cubrid_error_msg

<!-- Source: PHP Documentation, php/doc-en, reference/cubrid/functions/cubrid-error-msg.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

cubrid_error_msg

Get last error message for the most recent function call

# Description

    string cubrid_error_msg()

The `cubrid_error_msg` function is used to get the error message that occurred during the use of CUBRID API. Usually, it gets error message when API returns false as its return value.

# Parameters

# Return Values

Error message that occurred.

# Examples

<div class="example">

<div class="title">

`cubrid_error_msg` example

</div>

```
<?php
$conn = cubrid_connect("localhost", 33000, "demodb");

if (!@cubrid_schema($conn, 100000)) {
    printf("Error facility: %d\nError code: %d\nError msg: %s\n",
        cubrid_error_code_facility(), cubrid_error_code(), cubrid_error_msg());

    cubrid_disconnect($conn);
    exit;
}
?>

   
```

    Error facility: 2
    Error code: -10015
    Error msg: Invalid T_CCI_SCH_TYPE value

       

</div>

# See Also

cubrid_error_code

cubrid_error_code_facility

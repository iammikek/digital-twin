<!-- Source: PHP Documentation, php/doc-en, reference/cubrid/functions/cubrid-error-code.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

cubrid_error_code

Get error code for the most recent function call

# Description

    int cubrid_error_code()

The `cubrid_error_code` function is used to get the error code of the error that occurred during the API execution. Usually, it gets the error code when API returns false as its return value.

# Parameters

# Return Values

Error code of the error that occurred, or `0` (zero) if no error occurred.

# Examples

<div class="example">

<div class="title">

`cubrid_error_code` example

</div>

```
<?php
$conn = cubrid_connect("localhost", 33000, "demodb");
$req = cubrid_prepare($conn , "SELECT * FROM code WHERE s_name=?");

$req = @cubrid_execute($req);
if (!$req) {
    printf("Error facility: %d\nError code: %d\nError msg: %s\n",
        cubrid_error_code_facility(), cubrid_error_code(), cubrid_error_msg());

    cubrid_disconnect($conn);
    exit;
}
?>

   
```

    Error facility: 4
    Error code: -30015
    Error msg: Some parameter not binded

       

</div>

# See Also

cubrid_error_code_facility

cubrid_error_msg

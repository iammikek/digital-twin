<!-- Source: PHP Documentation, php/doc-en, reference/cubrid/functions/cubrid-error-code-facility.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

cubrid_error_code_facility

Get the facility code of error

# Description

    int cubrid_error_code_facility()

The `cubrid_error_code_facility` function is used to get the facility code (level in which the error occurred) from the error code of the error that occurred during the API execution. Usually, you can get the error code when API returns false as its return value.

# Parameters

# Return Values

Facility code of the error code that occurred: `CUBRID_FACILITY_DBMS`, `CUBRID_FACILITY_CAS`, `CUBRID_FACILITY_CCI`, `CUBRID_FACILITY_CLIENT`.

# Examples

<div class="example">

<div class="title">

`cubrid_error_code_facility` example

</div>

```
<?php
$conn = cubrid_connect("localhost", 33000, "demodb");
$req = @cubrid_execute($conn, "SELECT * FROM unknown");
if (!$req) {
    printf("Error facility: %d\nError code: %d\nError msg: %s\n",
        cubrid_error_code_facility(), cubrid_error_code(), cubrid_error_msg());

    cubrid_disconnect($conn);
    exit;
}
?>

   
```

    Error facility: 1
    Error code: -493
    Error msg: Syntax: In line 1, column 15 before END OF STATEMENT
    Syntax error: unexpected 'unknown'

       

</div>

# See Also

cubrid_error_code

cubrid_error_msg

<!-- Source: PHP Documentation, php/doc-en, reference/oci8/functions/oci-num-rows.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

oci_num_rows

Returns number of rows affected during statement execution

# Description

    int oci_num_rows(resource $statement)

Gets the number of rows affected during statement execution.

# Parameters

`statement`  
A valid OCI statement identifier.

# Return Values

Returns the number of rows affected as an integer,

# Examples

<div class="example">

<div class="title">

`oci_num_rows` example

</div>

```
<?php

$conn = oci_connect("hr", "hrpwd", "localhost/XE");
if (!$conn) {
    $m = oci_error();
    trigger_error(htmlentities($m['message']), E_USER_ERROR);
}

$stid = oci_parse($conn, "create table emp2 as select * from employees");
oci_execute($stid);
echo oci_num_rows($stid) . " rows inserted.<br />\n";
oci_free_statement($stid);

$stid = oci_parse($conn, "delete from emp2");
oci_execute($stid, OCI_DEFAULT);
echo oci_num_rows($stid) . " rows deleted.<br />\n";
oci_commit($conn);
oci_free_statement($stid);

$stid = oci_parse($conn, "drop table emp2");
oci_execute($stid);
oci_free_statement($stid);

oci_close($conn);

?>

    
```

</div>

# Notes

> [!NOTE]
> This function *does not* return number of rows selected! For SELECT statements this function will return the number of rows, that were fetched to the buffer with `oci_fetch*` functions.

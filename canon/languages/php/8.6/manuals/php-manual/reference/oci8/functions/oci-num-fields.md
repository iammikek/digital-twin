<!-- Source: PHP Documentation, php/doc-en, reference/oci8/functions/oci-num-fields.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

oci_num_fields

Returns the number of result columns in a statement

# Description

    int oci_num_fields(resource $statement)

Gets the number of columns in the given `statement`.

# Parameters

`statement`  
A valid OCI statement identifier.

# Return Values

Returns the number of columns as an `int`.

# Examples

<div class="example">

<div class="title">

`oci_num_fields` example

</div>

```
<?php

// Create the table with:
//   CREATE TABLE mytab (id NUMBER, quantity NUMBER);

$conn = oci_connect("hr", "hrpwd", "localhost/XE");
if (!$conn) {
    $m = oci_error();
    trigger_error(htmlentities($m['message']), E_USER_ERROR);
}

$stid = oci_parse($conn, "SELECT * FROM mytab");
oci_execute($stid, OCI_DESCRIBE_ONLY); // Use OCI_DESCRIBE_ONLY if not fetching rows

$ncols = oci_num_fields($stid);
for ($i = 1; $i <= $ncols; $i++) {
    echo oci_field_name($stid, $i) . " " . oci_field_type($stid, $i) . "<br>\n";
}

// Outputs:
//    ID NUMBER
//    QUANTITY NUMBER

oci_free_statement($stid);
oci_close($conn);

?>

    
```

</div>

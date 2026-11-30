<!-- Source: PHP Documentation, php/doc-en, reference/oci8/functions/oci-field-is-null.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

oci_field_is_null

Checks if a field in the currently fetched row is

null

# Description

    bool oci_field_is_null(resource $statement, string $column)

Checks if the given `column` from the current row of `statement` is `null`.

# Parameters

`statement`  
A valid OCI statement identifier.

`column`  
Can be the field's index (1-based) or name.

# Return Values

Returns `true` if `column` is `null`, `false` otherwise.

# Examples

<div class="example">

<div class="title">

`oci_field_name` example

</div>

```
<?php

// Create the table with:
//   CREATE TABLE mytab (c1 NUMBER);
//   INSERT INTO mytab VALUES (1);
//   INSERT INTO mytab VALUES (NULL);

$conn = oci_connect("hr", "hrpwd", "localhost/XE");
if (!$conn) {
    $m = oci_error();
    trigger_error(htmlentities($m['message']), E_USER_ERROR);
}

$stid = oci_parse($conn, "SELECT * FROM mytab");
oci_execute($stid);

while (($row = oci_fetch_array($stid, OCI_RETURN_NULLS)) != false) {
    $ncols = oci_num_fields($stid);
    for ($col = 1; $col <= $ncols; $col++) {
        var_dump(oci_field_is_null($stid, $col));
    }    
}

// Outputs:
//    bool(false)
//    bool(true)

oci_free_statement($stid);
oci_close($conn);

?>

    
```

</div>

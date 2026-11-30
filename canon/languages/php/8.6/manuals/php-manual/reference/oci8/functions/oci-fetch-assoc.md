<!-- Source: PHP Documentation, php/doc-en, reference/oci8/functions/oci-fetch-assoc.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

oci_fetch_assoc

Returns the next row from a query as an associative array

# Description

    array oci_fetch_assoc(resource $statement)

Returns an associative array containing the next result-set row of a query. Each array entry corresponds to a column of the row. This function is typically called in a loop until it returns `false`, indicating no more rows exist.

Calling `oci_fetch_assoc` is identical to calling `oci_fetch_array` with `OCI_ASSOC` + `OCI_RETURN_NULLS`.

# Parameters

`statement`  

# Return Values

Returns an associative array. If there are no more rows in the `statement` then `false` is returned.

# Examples

<div class="example">

<div class="title">

`oci_fetch_assoc` Example

</div>

```
<?php

$conn = oci_connect('hr', 'welcome', 'localhost/XE');
if (!$conn) {
    $e = oci_error();
    trigger_error(htmlentities($e['message'], ENT_QUOTES), E_USER_ERROR);
}

$stid = oci_parse($conn, 'SELECT department_id, department_name FROM departments');
oci_execute($stid);

while (($row = oci_fetch_assoc($stid)) != false) {
    echo $row['DEPARTMENT_ID'] . " " . $row['DEPARTMENT_NAME'] . "<br>\n";
}

oci_free_statement($stid);
oci_close($conn);

?>

    
```

</div>

# Notes

> [!NOTE]
> See `oci_fetch_array` for more examples of fetching rows.

# See Also

`oci_fetch`, `oci_fetch_all`, `oci_fetch_array`, `oci_fetch_object`, `oci_fetch_row`

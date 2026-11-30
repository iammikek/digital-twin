<!-- Source: PHP Documentation, php/doc-en, reference/oci8/functions/oci-field-name.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

oci_field_name

Returns the name of a field from the statement

# Description

    string oci_field_name(resource $statement, string $column)

Returns the name of the `column`.

# Parameters

`statement`  
A valid OCI statement identifier.

`column`  
Can be the field's index (1-based) or name.

# Return Values

Returns the name as a string,

# Examples

<div class="example">

<div class="title">

`oci_field_name` example

</div>

```
<?php

// Create the table with:
//   CREATE TABLE mytab (number_col NUMBER, varchar2_col varchar2(1),
//                       clob_col CLOB, date_col DATE);

$conn = oci_connect("hr", "hrpwd", "localhost/XE");
if (!$conn) {
    $m = oci_error();
    trigger_error(htmlentities($m['message']), E_USER_ERROR);
}

$stid = oci_parse($conn, "SELECT * FROM mytab");
oci_execute($stid, OCI_DESCRIBE_ONLY); // Use OCI_DESCRIBE_ONLY if not fetching rows

echo "<table border=\"1\">\n";
echo "<tr>";
echo "<th>Name</th>";
echo "<th>Type</th>";
echo "<th>Length</th>";
echo "</tr>\n";

$ncols = oci_num_fields($stid);

for ($i = 1; $i <= $ncols; $i++) {
    $column_name  = oci_field_name($stid, $i);
    $column_type  = oci_field_type($stid, $i);

    echo "<tr>";
    echo "<td>$column_name</td>";
    echo "<td>$column_type</td>";
    echo "</tr>\n";
}

echo "</table>\n";

// Outputs:
//    Name           Type
//    NUMBER_COL    NUMBER
//    VARCHAR2_COL  VARCHAR2
//    CLOB_COL      CLOB
//    DATE_COL      DATE

oci_free_statement($stid);
oci_close($conn);

?>

    
```

</div>

# See Also

`oci_num_fields`, `oci_field_type`, `oci_field_size`

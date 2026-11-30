<!-- Source: PHP Documentation, php/doc-en, reference/oci8/functions/oci-result.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

oci_result

Returns field's value from the fetched row

# Description

    mixed oci_result(resource $statement, string $column)

Returns the data from `column` in the current row, fetched by `oci_fetch`.

# Parameters

`statement`  

`column`  
Can be either use the column number (1-based) or the column name. The case of the column name must be the case that Oracle meta data describes the column as, which is uppercase for columns created case insensitively.

# Return Values

Returns everything as strings except for abstract types (ROWIDs, LOBs and FILEs). Returns `false` on error.

# Examples

<div class="example">

<div class="title">

`oci_fetch` with `oci_result`

</div>

```
<?php

$conn = oci_connect('hr', 'welcome', 'localhost/XE');
if (!$conn) {
    $e = oci_error();
    trigger_error(htmlentities($e['message'], ENT_QUOTES), E_USER_ERROR);
}

$sql = 'SELECT location_id, city FROM locations WHERE location_id < 1200';
$stid = oci_parse($conn, $sql);
oci_execute($stid);

while (oci_fetch($stid)) {
    echo oci_result($stid, 'LOCATION_ID') . " is ";
    echo oci_result($stid, 'CITY') . "<br>\n";
}

// Displays:
//   1000 is Roma
//   1100 is Venice

oci_free_statement($stid);
oci_close($conn);

?>

    
```

</div>

# See Also

`oci_fetch_array`, `oci_fetch_assoc`, `oci_fetch_object`, `oci_fetch_row`, `oci_fetch_all`

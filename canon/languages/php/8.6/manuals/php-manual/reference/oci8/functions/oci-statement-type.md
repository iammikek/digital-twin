<!-- Source: PHP Documentation, php/doc-en, reference/oci8/functions/oci-statement-type.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

oci_statement_type

Returns the type of a statement

# Description

    string oci_statement_type(resource $statement)

Returns a keyword identifying the type of the OCI8 `statement`.

# Parameters

`statement`  
A valid OCI8 statement identifier from `oci_parse`.

# Return Values

Returns the type of `statement` as one of the following strings.

| Return String | Notes |
|---------------|-------|
| `ALTER`       |       |
| `BEGIN`       |       |
| `CALL`        |       |
| `CREATE`      |       |
| `DECLARE`     |       |
| `DELETE`      |       |
| `DROP`        |       |
| `INSERT`      |       |
| `SELECT`      |       |
| `UPDATE`      |       |
| `UNKNOWN`     |       |

Statement type

Returns `false` on error.

# Examples

<div class="example">

<div class="title">

`oci_statement_type` example

</div>

```
<?php

$conn = oci_connect('hr', 'welcome', 'localhost/XE');

$stid = oci_parse($conn, 'DELETE FROM departments WHERE department_id = 130;');
if (oci_statement_type($stid) == "DELETE") {
    trigger_error('You are not allowed to delete from this table', E_USER_ERROR);
}
else {
    oci_execute($stid);  // delete the row
}

oci_free_statement($stid);
oci_close($conn);

?>

    
```

</div>

<!-- Source: PHP Documentation, php/doc-en, reference/cubrid/functions/cubrid-current-oid.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

cubrid_current_oid

Get OID of the current cursor location

# Description

    string cubrid_current_oid(resource $req_identifier)

The `cubrid_current_oid` function is used to get the oid of the current cursor location from the query result. To use `cubrid_current_oid`, the query executed must be a updatable query, and the `CUBRID_INCLUDE_OID` option must be included during the query execution.

# Parameters

`req_identifier`  
Request identifier.

# Return Values

Oid of current cursor location, when process is successful,.

# Examples

<div class="example">

<div class="title">

`cubrid_current_oid` example

</div>

```
<?php
$conn = cubrid_connect("localhost", 33000, "demodb", "dba");

$req = cubrid_execute($conn, "SELECT * FROM code", CUBRID_INCLUDE_OID);
$oid = cubrid_current_oid($req);
$res = cubrid_get($conn, $oid);

print_r($res);

cubrid_disconnect($conn);
?>

   
```

    Array
    (
        [s_name] => X
        [f_name] => Mixed
    )

       

</div>

# See Also

cubrid_execute

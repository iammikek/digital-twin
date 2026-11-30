<!-- Source: PHP Documentation, php/doc-en, reference/cubrid/functions/cubrid-get-class-name.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

cubrid_get_class_name

Get the class name using OID

# Description

    string cubrid_get_class_name(resource $conn_identifier, string $oid)

The `cubrid_get_class_name` function is used to get the class name from `oid`. It doesn't work when selecting data from the system tables, for example db_class.

# Parameters

`conn_identifier`  
Connection identifier.

`oid`  
OID of the instance that you want to check the existence.

# Return Values

Class name when process is successful,.

# Examples

<div class="example">

<div class="title">

`cubrid_get_class_name` example

</div>

```
<?php
$conn = cubrid_connect("localhost", 33000, "demodb", "dba");

$req = cubrid_execute($conn, "SELECT * FROM code", CUBRID_INCLUDE_OID);
$oid = cubrid_current_oid($req);
$class_name = cubrid_get_class_name($conn, $oid);

print_r($class_name);

cubrid_disconnect($conn);
?>

   
```

    code

       

</div>

# See Also

cubrid_is_instance

cubrid_drop

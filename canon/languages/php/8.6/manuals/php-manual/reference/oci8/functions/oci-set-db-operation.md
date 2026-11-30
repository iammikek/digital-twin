<!-- Source: PHP Documentation, php/doc-en, reference/oci8/functions/oci-set-db-operation.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

oci_set_db_operation

Sets the database operation

# Description

    bool oci_set_db_operation(resource $connection, string $action)

Sets the DBOP for Oracle tracing.

The database operation name is registered with the database when the next 'round-trip' from PHP to the database occurs, typically when a SQL statement is executed.

The database operation can subsequently be queried from database administration views such as `V$SQL_MONITOR`.

The `oci_set_db_operation` function is available when OCI8 uses Oracle 12 (or later) Client libraries and Oracle Database 12 (or later).

# Parameters

`connection`  

`action`  
User chosen string.

# Return Values

# Examples

<div class="example">

<div class="title">

Setting the DBOP

</div>

```
<?php

$c = oci_connect('hr', 'welcome', 'localhost/XE');

// Record the operation
oci_set_db_operation($c, 'main query');

// Code that causes a round-trip, for example a query:
$s = oci_parse($c, 'select * from dual');
oci_execute($s);
oci_fetch_all($s, $res);

sleep(30);

?>

    
```

    // While the script is running, the administrator can see the database operations
    // being performed:

    sqlplus system/welcome
    SQL> select dbop_name from v$sql_monitor;

        

</div>

# Notes

# See Also

`oci_set_action`, `oci_set_module_name`, `oci_set_client_info`, `oci_set_client_identifier`

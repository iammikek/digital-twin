<!-- Source: PHP Documentation, php/doc-en, reference/oci8/functions/oci-set-module-name.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

oci_set_module_name

Sets the module name

# Description

    bool oci_set_module_name(resource $connection, string $name)

Sets the module name for Oracle tracing.

The module name is registered with the database when the next 'round-trip' from PHP to the database occurs, typically when an SQL statement is executed.

The name can subsequently be queried from database administration views such as `V$SESSION`. It can be used for tracing and monitoring such as with `V$SQLAREA` and `DBMS_MONITOR.SERV_MOD_ACT_STAT_ENABLE`.

The value may be retained across persistent connections.

# Parameters

`connection`  

`name`  
User chosen `string` up to 48 bytes long.

# Return Values

# Examples

<div class="example">

<div class="title">

Setting the module name

</div>

```
<?php

$c = oci_connect('hr', 'welcome', 'localhost/XE');

// Record the module
oci_set_module_name($c, 'Home Page');

// Code that causes a round-trip, for example a query:
$s = oci_parse($c, 'select * from dual');
oci_execute($s);
oci_fetch_all($s, $res);

sleep(30);
?>

    
```

    // While the script is running, the administrator can see the
    // modules in use:

    sqlplus system/welcome
    SQL> select module from v$session;

        

</div>

# Notes

# See Also

`oci_set_action`, `oci_set_client_info`, `oci_set_client_identifier`, `oci_set_db_operation`

<!-- Source: PHP Documentation, php/doc-en, reference/oci8/functions/oci-set-action.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

oci_set_action

Sets the action name

# Description

    bool oci_set_action(resource $connection, string $action)

Sets the action name for Oracle tracing.

The action name is registered with the database when the next 'round-trip' from PHP to the database occurs, typically when an SQL statement is executed.

The action name can subsequently be queried from database administration views such as `V$SESSION`. It can be used for tracing and monitoring such as with `V$SQLAREA` and `DBMS_MONITOR.SERV_MOD_ACT_STAT_ENABLE`.

The value may be retained across persistent connections.

# Parameters

`connection`  

`action`  
User chosen string up to 32 bytes long.

# Return Values

# Examples

<div class="example">

<div class="title">

Setting the action

</div>

```
<?php

$c = oci_connect('hr', 'welcome', 'localhost/XE');

// Record the action
oci_set_action($c, 'Friend Lookup');

// Code that causes a round-trip, for example a query:
$s = oci_parse($c, 'select * from dual');
oci_execute($s);
oci_fetch_all($s, $res);

sleep(30);

?>

    
```

    // While the script is running, the administrator can see the actions
    // being performed:

    sqlplus system/welcome
    SQL> select action from v$session;

        

</div>

# Notes

# See Also

`oci_set_module_name`, `oci_set_client_info`, `oci_set_client_identifier`, `oci_set_db_operation`

<!-- Source: PHP Documentation, php/doc-en, reference/oci8/functions/oci-set-client-info.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

oci_set_client_info

Sets the client information

# Description

    bool oci_set_client_info(resource $connection, string $client_info)

Sets the client information for Oracle tracing.

The client information is registered with the database when the next 'round-trip' from PHP to the database occurs, typically when an SQL statement is executed.

The client information can subsequently be queried from database administration views such as `V$SESSION`.

The value may be retained across persistent connections.

# Parameters

`connection`  

`client_info`  
User chosen string up to 64 bytes long.

# Return Values

# Examples

<div class="example">

<div class="title">

Setting the client information

</div>

```
<?php

$c = oci_connect('hr', 'welcome', 'localhost/XE');

// Record the client information
oci_set_client_info($c, 'My Application Version 2');

// Code that causes a round-trip, for example a query:
$s = oci_parse($c, 'select * from dual');
oci_execute($s);
oci_fetch_all($s, $res);

sleep(30);

?>

    
```

    // While the script is running, the administrator can see the client
    // information:

    sqlplus system/welcome
    SQL> select client_info from v$session;

        

</div>

# Notes

# See Also

`oci_set_module_name`, `oci_set_action`, `oci_set_client_identifier`, `oci_set_db_operation`

<!-- Source: PHP Documentation, php/doc-en, reference/mqseries/functions/mqseries-conn.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mqseries_conn

MQSeries MQCONN

# Description

    void mqseries_conn(string $qManagerName, resource $hconn, resource $compCode, resource $reason)

The `mqseries_conn` (MQCONN) call connects an application program to a queue manager. It provides a queue manager connection handle, which is used by the application on subsequent message queuing calls.

# Parameters

`qManagerName`  
Name of queue manager.

Name of the queue manager the application wishes to connect.

`hConn`  
Connection handle.

This handle represents the connection to the queue manager.

`compCode`  
Completion code.

`reason`  
Reason code qualifying the compCode.

# Return Values

# Examples

<div class="example">

<div class="title">

`mqseries_conn` example

</div>

```
<?php
    mqseries_conn('WMQ1', $conn, $comp_code, $reason);
    if ($comp_code !== MQSERIES_MQCC_OK) {
        printf("conn CompCode:%d Reason:%d Text:%s<br>\n", $comp_code, $reason, mqseries_strerror($reason));
        exit;
    }
?>

   
```

</div>

# See Also

mqseries_disc

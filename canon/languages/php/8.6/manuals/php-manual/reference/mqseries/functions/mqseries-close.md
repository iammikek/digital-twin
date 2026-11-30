<!-- Source: PHP Documentation, php/doc-en, reference/mqseries/functions/mqseries-close.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mqseries_close

MQSeries MQCLOSE

# Description

    void mqseries_close(resource $hconn, resource $hobj, int $options, resource $compCode, resource $reason)

The `mqseries_close` (MQCLOSE) call relinquishes access to an object, and is the inverse of the `mqseries_open` (MQOPEN) call.

# Parameters

`hConn`  
Connection handle.

This handle represents the connection to the queue manager.

`hObj`  
Object handle.

This handle represents the object to be used.

`options`  

`compCode`  
Completion code.

`reason`  
Reason code qualifying the compCode.

# Return Values

# Examples

<div class="example">

<div class="title">

`mqseries_close` example

</div>

```
<?php
    mqseries_close($conn, $obj, MQSERIES_MQCO_NONE, $comp_code, $reason);
    if ($comp_code !== MQSERIES_MQCC_OK) {
        printf("close CompCode:%d Reason:%d Text:%s<br>\n", $comp_code, $reason, mqseries_strerror($reason));
    }
?>

   
```

</div>

# See Also

mqseries_open

mqseries_conn

mqseries_connx

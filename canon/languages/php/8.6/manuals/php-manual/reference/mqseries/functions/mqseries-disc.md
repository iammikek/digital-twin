<!-- Source: PHP Documentation, php/doc-en, reference/mqseries/functions/mqseries-disc.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mqseries_disc

MQSeries MQDISC

# Description

    void mqseries_disc(resource $hconn, resource $compCode, resource $reason)

The `mqseries_disc` (MQDISC) call breaks the connection between the queue manager and the application program, and is the inverse of the `mqseries_conn` (MQCONN) or `mqseries_connx` (MQCONNX) call.

# Parameters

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

`mqseries_disc` example

</div>

```
<?php
    mqseries_disc($conn, $comp_code, $reason);
    if ($comp_code !== MQSERIES_MQCC_OK) {
        printf("disc CompCode:%d Reason:%d Text:%s<br>\n", $comp_code, $reason, mqseries_strerror($reason));
    }
?>

   
```

</div>

# See Also

mqseries_conn

mqseries_connx

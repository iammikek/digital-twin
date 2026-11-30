<!-- Source: PHP Documentation, php/doc-en, reference/mqseries/functions/mqseries-open.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mqseries_open

MQSeries MQOPEN

# Description

    void mqseries_open(resource $hconn, array $objDesc, int $option, resource $hobj, resource $compCode, resource $reason)

The `mqseries_open` (MQOPEN) call establishes access to an object.

# Parameters

`hConn`  
Connection handle.

This handle represents the connection to the queue manager.

`objDesc`  
Object descriptor. (MQOD)

`options`  
Options that control the action of the function.

`hObj`  
Object handle.

This handle represents the object to be used.

`compCode`  
Completion code.

`reason`  
Reason code qualifying the compCode.

# Return Values

# Examples

<div class="example">

<div class="title">

`mqseries_open` example

</div>

```
<?php
    $mqods = array('ObjectName' => 'TESTQ');
    mqseries_open(
                $conn,
                $mqods,
                MQSERIES_MQOO_INPUT_AS_Q_DEF | MQSERIES_MQOO_FAIL_IF_QUIESCING | MQSERIES_MQOO_OUTPUT,
                $obj,
                $comp_code,
                $reason);
    if ($comp_code !== MQSERIES_MQCC_OK) {
        printf("open CompCode:%d Reason:%d Text:%s<br>\n", $comp_code, $reason, mqseries_strerror($reason));
        exit;
    }
?>

   
```

</div>

# See Also

mqseries_close

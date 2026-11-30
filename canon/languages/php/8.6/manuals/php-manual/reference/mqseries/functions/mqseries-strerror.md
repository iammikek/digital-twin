<!-- Source: PHP Documentation, php/doc-en, reference/mqseries/functions/mqseries-strerror.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mqseries_strerror

Returns the error message corresponding to a result code (MQRC)

# Description

    string mqseries_strerror(int $reason)

`mqseries_strerror` returns the message that correspond to the reason result code.

# Parameters

`reason`  
Reason code qualifying the compCode.

# Return Values

string representation of the reason code message.

# Examples

<div class="example">

<div class="title">

`mqseries_strerror` example

</div>

```
<?php
    if ($comp_code !== MQSERIES_MQCC_OK) {
        printf("open CompCode:%d Reason:%d Text:%s<br>\n", $comp_code, $reason, mqseries_strerror($reason));
        exit;
    }
?>

   
```

    Connx CompCode:2 Reason:2059 Text:Queue manager not available for connection.

       

</div>

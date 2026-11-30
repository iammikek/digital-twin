<!-- Source: PHP Documentation, php/doc-en, reference/snmp/snmp/geterror.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SNMP::getError

Get last error message

# Description

    string SNMP::getError()

Returns string with error from last SNMP request.

# Parameters

# Return Values

String describing error from last SNMP request.

# Examples

<div id="snmp.geterror.example.basic" class="example">

<div class="title">

SNMP::getError example

</div>

```
<?php
$session = new SNMP(SNMP::VERSION_2c, '127.0.0.1', 'boguscommunity');
var_dump(@$session->get('.1.3.6.1.2.1.1.1.0'));
var_dump($session->getError());
?>

   
```

    bool(false)
    string(26) "No response from 127.0.0.1"

       

</div>

# See Also

SNMP::getErrno

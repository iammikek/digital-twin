<!-- Source: PHP Documentation, php/doc-en, reference/snmp/snmp/geterrno.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SNMP::getErrno

Get last error code

# Description

    int SNMP::getErrno()

Returns error code from last SNMP request.

# Parameters

# Return Values

Returns one of SNMP error code values described in constants chapter.

# Examples

<div id="snmp.geterrno.example.basic" class="example">

<div class="title">

SNMP::getErrno example

</div>

```
<?php
$session = new SNMP(SNMP::VERSION_2c, '127.0.0.1', 'boguscommunity');
var_dump(@$session->get('.1.3.6.1.2.1.1.1.0'));
var_dump($session->getErrno() == SNMP::ERRNO_TIMEOUT);
?>

   
```

    bool(false)
    bool(true)

       

</div>

# See Also

SNMP::getError

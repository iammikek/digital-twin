<!-- Source: PHP Documentation, php/doc-en, reference/snmp/functions/snmp-get-valueretrieval.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

snmp_get_valueretrieval

Return the method how the SNMP values will be returned

# Description

    int snmp_get_valueretrieval()

# Parameters

# Return Values

OR-ed combination of constants ( `SNMP_VALUE_LIBRARY` or `SNMP_VALUE_PLAIN` ) with possible SNMP_VALUE_OBJECT set.

# Examples

<div class="example">

<div class="title">

Using `snmp_get_valueretrieval`

</div>

```
<?php
 $ret = snmpget('localhost', 'public', 'IF-MIB::ifName.1');
 if (snmp_get_valueretrieval() & SNMP_VALUE_OBJECT) {
   echo $ret->value;
 } else {
   echo $ret;
 }
?>

   
```

</div>

# See Also

snmp_set_valueretrieval

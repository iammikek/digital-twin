<!-- Source: PHP Documentation, php/doc-en, reference/snmp/functions/snmp-set-quick-print.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

snmp_set_quick_print

Set the value of

enable

within the NET-

SNMP

library

# Description

    true snmp_set_quick_print(bool $enable)

Sets the value of `enable` within the NET-SNMP library. When this is set (1), the SNMP library will return 'quick printed' values. This means that just the value will be printed. When `enable` is not enabled (default) the NET-SNMP library prints extra information including the type of the value (i.e. IpAddress or OID). Additionally, if quick_print is not enabled, the library prints additional hex values for all strings of three characters or less.

By default the NET-SNMP library returns verbose values, quick_print is used to return only the value.

Currently strings are still returned with extra quotes, this will be corrected in a later release.

# Parameters

`enable`  

# Return Values

# Changelog

| Version | Description |
|---------|-------------|

# Examples

Setting quick_print is often used when using the information returned rather than displaying it.

<div class="example">

<div class="title">

Using `snmp_set_quick_print`

</div>

```
<?php
snmp_set_quick_print(0);
$a = snmpget("127.0.0.1", "public", ".1.3.6.1.2.1.2.2.1.9.1");
echo "$a\n";
snmp_set_quick_print(1);
$a = snmpget("127.0.0.1", "public", ".1.3.6.1.2.1.2.2.1.9.1");
echo "$a\n";
?>

   
```

    'Timeticks: (0) 0:00:00.00'
    '0:00:00.00'

       

</div>

# See Also

snmp_get_quick_print

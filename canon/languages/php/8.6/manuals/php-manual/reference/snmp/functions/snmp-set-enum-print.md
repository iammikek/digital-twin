<!-- Source: PHP Documentation, php/doc-en, reference/snmp/functions/snmp-set-enum-print.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

snmp_set_enum_print

Return all values that are enums with their enum value instead of the raw integer

# Description

    true snmp_set_enum_print(bool $enable)

This function toggles if snmpwalk/snmpget etc. should automatically lookup enum values in the MIB and return them together with their human readable string.

# Parameters

`enable`  
As the value is interpreted as boolean by the Net-SNMP library, it can only be "0" or "1".

# Return Values

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

Using `snmp_set_enum_print`

</div>

```
<?php
 snmp_set_enum_print(0);
 echo snmpget('localhost', 'public', 'IF-MIB::ifOperStatus.3') . "\n";
 snmp_set_enum_print(1);
 echo snmpget('localhost', 'public', 'IF-MIB::ifOperStatus.3') . "\n";
?>

   
```

</div>

The above would return INTEGER: up(1) INTEGER: 1

<!-- Source: PHP Documentation, php/doc-en, reference/snmp/functions/snmp-set-output-option.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

snmp_set_output_option

Set an option for formatting the returned values

# Description

    void snmp_set_output_option(Snmp\Output $option, bool $enable)

Enables or disables an option that controls how the Net-SNMP library formats the values and OIDs returned by the SNMP functions, such as `snmp2_get` or `snmp2_real_walk`.

A new `SNMP` object takes its initial output options from the values set with this function. To change an option for a single session, set the corresponding property of the `SNMP` object instead.

# Parameters

`option`  
The option to set. See Snmp\Output for the available options.

`enable`  
Whether to enable the option.

# Return Values

# Examples

<div class="example">

<div class="title">

Formatting `TimeTicks` and table indexes

</div>

```
<?php

var_dump(snmp2_get('localhost', 'public', 'SNMPv2-MIB::sysUpTime.0'));

snmp_set_output_option(Snmp\Output::NumericTimeticks, true);
var_dump(snmp2_get('localhost', 'public', 'SNMPv2-MIB::sysUpTime.0'));

snmp_set_output_option(Snmp\Output::ExtendedIndex, true);
var_dump(snmp2_real_walk('localhost', 'public', 'IF-MIB::ifDescr'));

?>

   
```

    string(40) "Timeticks: (14096763) 1 day, 15:09:27.63"
    string(8) "14096763"
    array(2) {
      ["IF-MIB::ifDescr[1]"]=>
      string(10) "STRING: lo"
      ["IF-MIB::ifDescr[2]"]=>
      string(12) "STRING: eth0"
    }

       

</div>

# See Also

Snmp\Output

snmp_set_string_output_format

snmp_set_oid_output_format

snmp_set_quick_print

snmp_set_enum_print

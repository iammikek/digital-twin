<!-- Source: PHP Documentation, php/doc-en, reference/snmp/functions/snmp-get-quick-print.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

snmp_get_quick_print

Fetches the current value of the NET-SNMP library's quick_print setting

# Description

    bool snmp_get_quick_print()

Returns the current value stored in the NET-SNMP Library for quick_print. quick_print is off by default.

# Parameters

# Return Values

Returns `true` if quick_print is on, `false` otherwise.

# Examples

<div class="example">

<div class="title">

`snmp_get_quick_print` example

</div>

```
<?php
$quickprint = snmp_get_quick_print();
?>

   
```

</div>

# See Also

snmp_set_quick_print

for a full description of what quick_print does.

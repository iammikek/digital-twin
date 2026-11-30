<!-- Source: PHP Documentation, php/doc-en, reference/snmp/functions/snmp2-set.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

snmp2_set

Set the value of an

SNMP

object

# Description

    bool snmp2_set(string $hostname, string $community, array $object_id, array $type, array $value, [int $timeout = -1], [int $retries = -1])

`snmp2_set` is used to set the value of an SNMP object specified by the `object_id`.

# Parameters

`hostname`  
The hostname of the SNMP agent (server).

`community`  
The write community.

`object_id`  
The SNMP object id.

`type`  

`value`  
The new value.

`timeout`  
The number of microseconds until the first timeout.

`retries`  
The number of times to retry if timeouts occur.

# Return Values

If the SNMP host rejects the data type, an E_WARNING message like "Warning: Error in packet. Reason: (badValue) The value given has the wrong type or length." is shown. If an unknown or invalid OID is specified the warning probably reads "Could not add variable".

# Errors/Exceptions

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

Using `snmp2_set`

</div>

```
<?php
  snmp2_set("localhost", "public", "IF-MIB::ifAlias.3", "s", "foo");
?>
 
    
```

</div>

<div class="example">

<div class="title">

Using `snmp2_set` for setting BITS SNMP object id

</div>

```
<?php
  snmp2_set("localhost", "public", 'FOO-MIB::bar.42', 'b', '0 1 2 3 4');
// or
  snmp2_set("localhost", "public", 'FOO-MIB::bar.42', 'x', 'F0');
?>
 
    
```

</div>

# See Also

snmp2_get

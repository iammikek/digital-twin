<!-- Source: PHP Documentation, php/doc-en, reference/snmp/functions/snmp2-getnext.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

snmp2_getnext

Fetch the

SNMP

object which follows the given object id

# Description

    mixed snmp2_getnext(string $hostname, string $community, array $object_id, [int $timeout = -1], [int $retries = -1])

The `snmp2_getnext` function is used to read the value of the SNMP object that follows the specified `object_id`.

# Parameters

`hostname`  
The hostname of the SNMP agent (server).

`community`  
The read community.

`object_id`  
The SNMP object id which precedes the wanted one.

`timeout`  
The number of microseconds until the first timeout.

`retries`  
The number of times to retry if timeouts occur.

# Return Values

Returns SNMP object value on success or `false` on error. In case of an error, an E_WARNING message is shown.

# Errors/Exceptions

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

Using `snmp2_getnext`

</div>

```
<?php
$nameOfSecondInterface = snmp2_getnext('localhost', 'public', 'IF-MIB::ifName.1');
?>

   
```

</div>

# See Also

snmp2_get

snmp2_walk

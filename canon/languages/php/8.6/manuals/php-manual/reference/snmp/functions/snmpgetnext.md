<!-- Source: PHP Documentation, php/doc-en, reference/snmp/functions/snmpgetnext.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

snmpgetnext

Fetch the

SNMP

object which follows the given object id

# Description

    mixed snmpgetnext(string $hostname, string $community, array $object_id, [int $timeout = -1], [int $retries = -1])

The `snmpgetnext` function is used to read the value of the SNMP object that follows the specified `object_id`.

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

Using `snmpgetnext`

</div>

```
<?php
$nameOfSecondInterface = snmpgetnext('localhost', 'public', 'IF-MIB::ifName.1');
?>

   
```

</div>

# See Also

snmpget

snmpwalk

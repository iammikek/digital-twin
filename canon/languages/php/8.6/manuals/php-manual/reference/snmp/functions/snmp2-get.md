<!-- Source: PHP Documentation, php/doc-en, reference/snmp/functions/snmp2-get.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

snmp2_get

Fetch an

SNMP

object

# Description

    mixed snmp2_get(string $hostname, string $community, array $object_id, [int $timeout = -1], [int $retries = -1])

The `snmp2_get` function is used to read the value of an SNMP object specified by the `object_id`.

# Parameters

`hostname`  
The SNMP agent.

`community`  
The read community.

`object_id`  
The SNMP object.

`timeout`  
The number of microseconds until the first timeout.

`retries`  
The number of times to retry if timeouts occur.

# Return Values

Returns SNMP object value on success or `false` on error.

# Errors/Exceptions

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

Using `snmp2_get`

</div>

```
<?php
$syscontact = snmp2_get("127.0.0.1", "public", "system.SysContact.0");
?>

   
```

</div>

# See Also

snmp2_set

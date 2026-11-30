<!-- Source: PHP Documentation, php/doc-en, reference/snmp/functions/snmp3-getnext.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

snmp3_getnext

Fetch the

SNMP

object which follows the given object id

# Description

    mixed snmp3_getnext(string $hostname, string $security_name, string $security_level, string $auth_protocol, string $auth_passphrase, string $privacy_protocol, string $privacy_passphrase, array $object_id, [int $timeout = -1], [int $retries = -1])

The `snmp3_getnext` function is used to read the value of the SNMP object that follows the specified `object_id`.

# Parameters

`hostname`  
The hostname of the SNMP agent (server).

`security_name`  

`security_level`  

`auth_protocol`  

`auth_passphrase`  

`privacy_protocol`  

`privacy_passphrase`  

`object_id`  
The SNMP object id.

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

Using `snmp3_getnext`

</div>

```
<?php
$nameOfSecondInterface = snmp3_getnext('localhost', 'james', 'authPriv', 'SHA', 'secret007', 'AES', 'secret007', 'IF-MIB::ifName.1');
?>

   
```

</div>

# See Also

snmp3_get

snmp3_walk

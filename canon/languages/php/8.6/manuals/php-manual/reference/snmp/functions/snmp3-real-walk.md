<!-- Source: PHP Documentation, php/doc-en, reference/snmp/functions/snmp3-real-walk.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

snmp3_real_walk

Return all objects including their respective object ID within the specified one

# Description

    array snmp3_real_walk(string $hostname, string $security_name, string $security_level, string $auth_protocol, string $auth_passphrase, string $privacy_protocol, string $privacy_passphrase, array $object_id, [int $timeout = -1], [int $retries = -1])

The `snmp3_real_walk` function is used to traverse over a number of SNMP objects starting from `object_id` and return not only their values but also their object ids.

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

Returns an associative array of the SNMP object ids and their values on success or `false` on error. In case of an error, an E_WARNING message is shown.

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

Using `snmp3_real_walk`

</div>

```
<?php
 var_export(snmp3_real_walk('localhost', 'james', 'authPriv', 'SHA', 'secret007', 'AES', 'secret007', 'IF-MIB::ifName'));
?>

   
```

The above will output something like: array ( 'IF-MIB::ifName.1' =\> 'STRING: lo', 'IF-MIB::ifName.2' =\> 'STRING: eth0', 'IF-MIB::ifName.3' =\> 'STRING: eth2', 'IF-MIB::ifName.4' =\> 'STRING: sit0', 'IF-MIB::ifName.5' =\> 'STRING: sixxs', )

</div>

# See Also

snmpwalk

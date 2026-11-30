<!-- Source: PHP Documentation, php/doc-en, reference/snmp/functions/snmp3-set.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

snmp3_set

Set the value of an SNMP object

# Description

    bool snmp3_set(string $hostname, string $security_name, string $security_level, string $auth_protocol, string $auth_passphrase, string $privacy_protocol, string $privacy_passphrase, array $object_id, array $type, array $value, [int $timeout = -1], [int $retries = -1])

`snmp3_set` is used to set the value of an SNMP object specified by the `object_id`.

The authentication and privacy arguments must always be passed, but their values are ignored when `security_level` does not use them.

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

`type`  

`value`  
The new value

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

Using `snmp3_set`

</div>

```
<?php
  snmp3_set('localhost', 'james', 'authPriv', 'SHA', 'secret007', 'AES', 'secret007', 'IF-MIB::ifAlias.3', 's', "foo");
?>
 
    
```

</div>

<div class="example">

<div class="title">

Using `snmp3_set` for setting BITS SNMP object id

</div>

```
<?php
  snmp3_set('localhost', 'james', 'authPriv', 'SHA', 'secret007', 'AES', 'secret007', 'FOO-MIB::bar.42', 'b', '0 1 2 3 4');
// or
  snmp3_set('localhost', 'james', 'authPriv', 'SHA', 'secret007', 'AES', 'secret007', 'FOO-MIB::bar.42', 'x', 'F0');
?>
 
    
```

</div>

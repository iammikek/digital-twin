<!-- Source: PHP Documentation, php/doc-en, reference/snmp/snmp/get.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SNMP::get

Fetch an

SNMP

object

# Description

    mixed SNMP::get(array $objectId, [bool $preserveKeys = false])

Fetch an SNMP object specified in `objectId` using GET query.

# Parameters

If `objectId` is a string, then SNMP::get will return SNMP object as string. If `objectId` is an array, all requested SNMP objects will be returned as associative array of the SNMP object ids and their values.

`objectId`  
The SNMP object (OID) or objects

`preserveKeys`  
When `objectId` is an array and `preserveKeys` set to `true` keys in results will be taken exactly as in `objectId`, otherwise `SNMP::oid_output_format` property is used to determinate the form of keys.

# Return Values

Returns SNMP objects requested as string or array depending on `objectId` type or `false` on error.

# Examples

<div id="snmp.get.example.singleoid" class="example">

<div class="title">

Single SNMP object

</div>

Single SNMP object may be requested in two ways: as string resulting string return value or as single-element array with associative array as output.

```
<?php
  $session = new SNMP(SNMP::VERSION_1, "127.0.0.1", "public");
  $sysdescr = $session->get("sysDescr.0");
  echo "$sysdescr\n";
  $sysdescr = $session->get(array("sysDescr.0"));
  print_r($sysdescr);
?>

   
```

    STRING: Test server
    Array
    (
        [SNMPv2-MIB::sysDescr.0] => STRING: Test server
    )

       

</div>

<div id="snmp.get.example.oidarray" class="example">

<div class="title">

Multiple SNMP objects

</div>

```
  $session = new SNMP(SNMP::VERSION_1, "127.0.0.1", "public");
  $results = $session->get(array("sysDescr.0", "sysName.0"));
  print_r($results);
  $session->close();

   
```

    Array
    (
        [SNMPv2-MIB::sysDescr.0] => STRING: Test server
        [SNMPv2-MIB::sysName.0] => STRING: myhost.nodomain
    )

       

</div>

# See Also

SNMP::getErrno

SNMP::getError

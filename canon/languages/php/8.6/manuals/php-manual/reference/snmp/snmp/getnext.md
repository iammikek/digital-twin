<!-- Source: PHP Documentation, php/doc-en, reference/snmp/snmp/getnext.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SNMP::getnext

Fetch an

SNMP

object which follows the given object id

# Description

    mixed SNMP::getnext(array $objectId)

Fetch an SNMP object that follows specified `objectId`.

# Parameters

If `objectId` is a string, then SNMP::getnext will return SNMP object as string. If `objectId` is an array, all requested SNMP objects will be returned as associative array of the SNMP object ids and their values.

`objectId`  
The SNMP object (OID) or objects

# Return Values

Returns SNMP objects requested as string or array depending on `objectId` type or `false` on error.

# Examples

<div id="snmp.getnext.example.singleoid" class="example">

<div class="title">

Single SNMP object

</div>

Single SNMP object may be requested in two ways: as string resulting string return value or as single-element array with associative array as output.

```
<?php
  $session = new SNMP(SNMP::VERSION_1, "127.0.0.1", "public");
  $nsysdescr = $session->getnext("sysDescr.0");
  echo "$nsysdescr\n";
  $nsysdescr = $session->getnext(array("sysDescr.0"));
  print_r($nsysdescr);
?>

   
```

    OID: NET-SNMP-MIB::netSnmpAgentOIDs.8
    Array
    (
        [SNMPv2-MIB::sysObjectID.0] => OID: NET-SNMP-MIB::netSnmpAgentOIDs.8
    )

       

</div>

<div id="snmp.getnext.example.oidarray" class="example">

<div class="title">

Multiple SNMP objects

</div>

```
<?php
  $session = new SNMP(SNMP::VERSION_1, "127.0.0.1", "public");
  $results = $session->getnext(array("sysDescr.0", "sysName.0"));
  print_r($results);
  $session->close();
?>

   
```

    Array
    (
        [SNMPv2-MIB::sysObjectID.0] => OID: NET-SNMP-MIB::netSnmpAgentOIDs.8
        [SNMPv2-MIB::sysLocation.0] => STRING: Nowhere
    )

       

</div>

# See Also

SNMP::getErrno

SNMP::getError

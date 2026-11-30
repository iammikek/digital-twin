<!-- Source: PHP Documentation, php/doc-en, reference/snmp/snmp/set.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SNMP::set

Set the value of an SNMP object

# Description

    bool SNMP::set(array $objectId, array $type, array $value)

Requests remote SNMP agent setting the value of one or more SNMP objects specified by the `objectId`.

# Parameters

`objectId`  
The SNMP object id

When count of OIDs in object_id array is greater than max_oids object property set method will have to use multiple queries to perform requested value updates. In this case type and value checks are made per-chunk so second or subsequent requests may fail due to wrong type or value for OID requested. To mark this a warning is raised when count of OIDs in object_id array is greater than max_oids.

`type`  

`value`  
The new value.

# Return Values

# Examples

<div id="snmp.set.example.basic" class="example">

<div class="title">

Set single SNMP object id

</div>

```
<?php
  $session = new SNMP(SNMP::VERSION_2C, "127.0.0.1", "private");
  $session->set('SNMPv2-MIB::sysContact.0', 's', "Nobody");
?>

   
```

</div>

<div id="snmp.set.example.multiple" class="example">

<div class="title">

Set multiple values using single SNMP::set call

</div>

```
<?php
  $session = new SNMP(SNMP::VERSION_2C, "127.0.0.1", "private");
  $session->set(array('SNMPv2-MIB::sysContact.0', 'SNMPv2-MIB::sysLocation.0'), array('s', 's'), array("Nobody", "Nowhere"));
// or
  $session->set(array('SNMPv2-MIB::sysContact.0', 'SNMPv2-MIB::sysLocation.0'), 's', array("Nobody", "Nowhere"));
?>

   
```

</div>

<div id="snmp.set.example.bits" class="example">

<div class="title">

Using SNMP::set for setting BITS SNMP object id

</div>

```
<?php
  $session = new SNMP(SNMP::VERSION_2C, "127.0.0.1", "private");
  $session->set('FOO-MIB::bar.42', 'b', '0 1 2 3 4');
// or
  $session->set('FOO-MIB::bar.42', 'x', 'F0');
?>
 
    
```

</div>

# See Also

SNMP::get

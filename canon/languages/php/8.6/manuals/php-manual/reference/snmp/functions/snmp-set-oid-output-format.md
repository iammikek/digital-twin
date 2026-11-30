<!-- Source: PHP Documentation, php/doc-en, reference/snmp/functions/snmp-set-oid-output-format.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

snmp_set_oid_output_format

Set the OID output format

# Description

    true snmp_set_oid_output_format(Snmp\OidOutput $format)

`snmp_set_oid_output_format` sets the output format to be full or numeric.

# Parameters

`format`  
A case of the Snmp\OidOutput enum, or one of the `SNMP_OID_OUTPUT_*` constants.

|  |  |
|----|----|
| `SNMP_OID_OUTPUT_FULL` | .iso.org.dod.internet.mgmt.mib-2.system.sysUpTime.sysUpTimeInstance |
| `SNMP_OID_OUTPUT_NUMERIC` | .1.3.6.1.2.1.1.3.0 |
| `SNMP_OID_OUTPUT_MODULE` | DISMAN-EVENT-MIB::sysUpTimeInstance |
| `SNMP_OID_OUTPUT_SUFFIX` | sysUpTimeInstance |
| `SNMP_OID_OUTPUT_UCD` | system.sysUpTime.sysUpTimeInstance |
| `SNMP_OID_OUTPUT_NONE` | Undefined |

OID .1.3.6.1.2.1.1.3.0 representation for various `format` values

# Return Values

# Errors/Exceptions

Throws a ValueError if `format` is an `int` that is not one of the `SNMP_OID_OUTPUT_*` constants.

# Changelog

| Version | Description |
|----|----|
| 8.6.0 | `format` now also accepts a case of the Snmp\OidOutput enum. |
| 8.0.0 | Now throws a ValueError if `format` is not valid. Previously, an `E_WARNING` was raised and `false` was returned. |

# Examples

<div class="example">

<div class="title">

Using `snmprealwalk`

</div>

```
<?php

 snmp_read_mib("/usr/share/mibs/netsnmp/NET-SNMP-TC");

 // default or SNMP_OID_OUTPUT_MODULE
 print_r( snmprealwalk('localhost', 'public', 'RFC1213-MIB::sysObjectID') );

 snmp_set_oid_output_format(SNMP_OID_OUTPUT_NUMERIC);
 print_r( snmprealwalk('localhost', 'public', 'RFC1213-MIB::sysObjectID') );

 snmp_set_oid_output_format(SNMP_OID_OUTPUT_FULL);
 print_r( snmprealwalk('localhost', 'public', 'RFC1213-MIB::sysObjectID') );
?>

   
```

The above would output: Array ( \[RFC1213-MIB::sysObjectID.0\] =\> OID: NET-SNMP-TC::linux ) Array ( \[.1.3.6.1.2.1.1.2.0\] =\> OID: .1.3.6.1.4.1.8072.3.2.10 ) Array ( \[.iso.org.dod.internet.mgmt.mib-2.system.sysObjectID.0\] =\> OID: .iso.org.dod.internet.private.enterprises.netSnmp.netSnmpEnumerations.netSnmpAgentOIDs.linux )

</div>

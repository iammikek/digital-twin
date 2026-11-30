<!-- Source: PHP Documentation, php/doc-en, reference/snmp/snmp.oidoutput.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="enum">

The Snmp\OidOutput enum lists the formats in which the Net-SNMP library prints an OID. It is accepted by `snmp_set_oid_output_format` and SNMP::setOidOutputFormat. Each case is equivalent to the `SNMP_OID_OUTPUT_*` constant of the same name.

</div>

<div data-wrapper="1" role="enum">

The descriptions below show how the OID `.1.3.6.1.2.1.1.3.0` is printed in each format.

</div>

# Enum synopsis

<div data-wrapper="1" role="enum">

Snmp

</div>

<div data-wrapper="1" role="enum">

OidOutput

</div>

<div data-wrapper="1" role="enum">

Suffix

</div>

<div data-wrapper="1" role="enum">

Only the name of the

</div>

<div data-wrapper="1" role="enum">

MIB

</div>

<div data-wrapper="1" role="enum">

object, plus any instance sub-identifiers:

</div>

<div data-wrapper="1" role="enum">

sysUpTimeInstance

</div>

<div data-wrapper="1" role="enum">

. Equivalent to

</div>

<div data-wrapper="1" role="enum">

SNMP_OID_OUTPUT_SUFFIX

</div>

<div data-wrapper="1" role="enum">

.

</div>

<div data-wrapper="1" role="enum">

Module

</div>

<div data-wrapper="1" role="enum">

The name of the

</div>

<div data-wrapper="1" role="enum">

MIB

</div>

<div data-wrapper="1" role="enum">

module and of the object:

</div>

<div data-wrapper="1" role="enum">

DISMAN-EVENT-MIB::sysUpTimeInstance

</div>

<div data-wrapper="1" role="enum">

. Equivalent to

</div>

<div data-wrapper="1" role="enum">

SNMP_OID_OUTPUT_MODULE

</div>

<div data-wrapper="1" role="enum">

.

</div>

<div data-wrapper="1" role="enum">

Full

</div>

<div data-wrapper="1" role="enum">

The full list of

</div>

<div data-wrapper="1" role="enum">

MIB

</div>

<div data-wrapper="1" role="enum">

object names:

</div>

<div data-wrapper="1" role="enum">

.iso.org.dod.internet.mgmt.mib-2.system.sysUpTime.sysUpTimeInstance

</div>

<div data-wrapper="1" role="enum">

. Equivalent to

</div>

<div data-wrapper="1" role="enum">

SNMP_OID_OUTPUT_FULL

</div>

<div data-wrapper="1" role="enum">

.

</div>

<div data-wrapper="1" role="enum">

Numeric

</div>

<div data-wrapper="1" role="enum">

The numeric

</div>

<div data-wrapper="1" role="enum">

OID

</div>

<div data-wrapper="1" role="enum">

:

</div>

<div data-wrapper="1" role="enum">

.1.3.6.1.2.1.1.3.0

</div>

<div data-wrapper="1" role="enum">

. Equivalent to

</div>

<div data-wrapper="1" role="enum">

SNMP_OID_OUTPUT_NUMERIC

</div>

<div data-wrapper="1" role="enum">

.

</div>

<div data-wrapper="1" role="enum">

Ucd

</div>

<div data-wrapper="1" role="enum">

The traditional UCD-style output, which removes a series of standard prefixes from the

</div>

<div data-wrapper="1" role="enum">

OID

</div>

<div data-wrapper="1" role="enum">

:

</div>

<div data-wrapper="1" role="enum">

system.sysUpTime.sysUpTimeInstance

</div>

<div data-wrapper="1" role="enum">

. Equivalent to

</div>

<div data-wrapper="1" role="enum">

SNMP_OID_OUTPUT_UCD

</div>

<div data-wrapper="1" role="enum">

.

</div>

<div data-wrapper="1" role="enum">

None

</div>

<div data-wrapper="1" role="enum">

The

</div>

<div data-wrapper="1" role="enum">

OID

</div>

<div data-wrapper="1" role="enum">

is not printed, so the keys of the arrays returned by the walk functions are undefined. Equivalent to

</div>

<div data-wrapper="1" role="enum">

SNMP_OID_OUTPUT_NONE

</div>

<div data-wrapper="1" role="enum">

.

</div>

# See Also

<div data-wrapper="1" role="enum">

snmp_set_oid_output_format

</div>

<div data-wrapper="1" role="enum">

SNMP::setOidOutputFormat

</div>

<div data-wrapper="1" role="enum">

SNMP::\$oid_output_format

</div>

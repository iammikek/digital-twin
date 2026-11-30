<!-- Source: PHP Documentation, php/doc-en, reference/snmp/snmp.output.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="enum">

The Snmp\Output enum lists the options that control how the Net-SNMP library formats the values and OIDs it returns. They are set with `snmp_set_output_option`. Each option can also be set on a single `SNMP` session with the corresponding property.

</div>

# Enum synopsis

<div data-wrapper="1" role="enum">

Snmp

</div>

<div data-wrapper="1" role="enum">

Output

</div>

<div data-wrapper="1" role="enum">

NumericIndex

</div>

<div data-wrapper="1" role="enum">

Print table indexes numerically, instead of trying to interpret them as strings or

</div>

<div data-wrapper="1" role="enum">

OID

</div>

<div data-wrapper="1" role="enum">

s\. For instance,

</div>

<div data-wrapper="1" role="enum">

vacmSecurityModel.0."wes"

</div>

<div data-wrapper="1" role="enum">

is printed as

</div>

<div data-wrapper="1" role="enum">

vacmSecurityModel.0.3.119.101.115

</div>

<div data-wrapper="1" role="enum">

. Corresponds to the

</div>

<div data-wrapper="1" role="enum">

-Ob

</div>

<div data-wrapper="1" role="enum">

command-line option of Net-

</div>

<div data-wrapper="1" role="enum">

SNMP

</div>

<div data-wrapper="1" role="enum">

and to the

</div>

<div data-wrapper="1" role="enum">

SNMP::\$numeric_index

</div>

<div data-wrapper="1" role="enum">

property.

</div>

<div data-wrapper="1" role="enum">

EnumPrint

</div>

<div data-wrapper="1" role="enum">

Print enumeration values as numbers only, without their symbolic label. For instance,

</div>

<div data-wrapper="1" role="enum">

INTEGER: forwarding(1)

</div>

<div data-wrapper="1" role="enum">

is printed as

</div>

<div data-wrapper="1" role="enum">

INTEGER: 1

</div>

<div data-wrapper="1" role="enum">

. Corresponds to the

</div>

<div data-wrapper="1" role="enum">

-Oe

</div>

<div data-wrapper="1" role="enum">

command-line option of Net-

</div>

<div data-wrapper="1" role="enum">

SNMP

</div>

<div data-wrapper="1" role="enum">

, to

</div>

<div data-wrapper="1" role="enum">

snmp_set_enum_print

</div>

<div data-wrapper="1" role="enum">

and to the

</div>

<div data-wrapper="1" role="enum">

SNMP::\$enum_print

</div>

<div data-wrapper="1" role="enum">

property.

</div>

<div data-wrapper="1" role="enum">

EscapeQuotes

</div>

<div data-wrapper="1" role="enum">

Escape the quote characters in string table indexes. For instance,

</div>

<div data-wrapper="1" role="enum">

vacmSecurityModel.0."wes"

</div>

<div data-wrapper="1" role="enum">

is printed as

</div>

<div data-wrapper="1" role="enum">

vacmSecurityModel.0.\\wes\\

</div>

<div data-wrapper="1" role="enum">

. Corresponds to the

</div>

<div data-wrapper="1" role="enum">

-OE

</div>

<div data-wrapper="1" role="enum">

command-line option of Net-

</div>

<div data-wrapper="1" role="enum">

SNMP

</div>

<div data-wrapper="1" role="enum">

and to the

</div>

<div data-wrapper="1" role="enum">

SNMP::\$escape_quotes

</div>

<div data-wrapper="1" role="enum">

property.

</div>

<div data-wrapper="1" role="enum">

QuickPrint

</div>

<div data-wrapper="1" role="enum">

Print only the value, without its type. For instance,

</div>

<div data-wrapper="1" role="enum">

STRING: router

</div>

<div data-wrapper="1" role="enum">

is printed as

</div>

<div data-wrapper="1" role="enum">

router

</div>

<div data-wrapper="1" role="enum">

. Corresponds to the

</div>

<div data-wrapper="1" role="enum">

-Oq

</div>

<div data-wrapper="1" role="enum">

command-line option of Net-

</div>

<div data-wrapper="1" role="enum">

SNMP

</div>

<div data-wrapper="1" role="enum">

, to

</div>

<div data-wrapper="1" role="enum">

snmp_set_quick_print

</div>

<div data-wrapper="1" role="enum">

and to the

</div>

<div data-wrapper="1" role="enum">

SNMP::\$quick_print

</div>

<div data-wrapper="1" role="enum">

property.

</div>

<div data-wrapper="1" role="enum">

NumericTimeticks

</div>

<div data-wrapper="1" role="enum">

Print

</div>

<div data-wrapper="1" role="enum">

TimeTicks

</div>

<div data-wrapper="1" role="enum">

values as raw numbers. For instance,

</div>

<div data-wrapper="1" role="enum">

Timeticks: (14096763) 1 day, 15:09:27.63

</div>

<div data-wrapper="1" role="enum">

is printed as

</div>

<div data-wrapper="1" role="enum">

14096763

</div>

<div data-wrapper="1" role="enum">

. Corresponds to the

</div>

<div data-wrapper="1" role="enum">

-Ot

</div>

<div data-wrapper="1" role="enum">

command-line option of Net-

</div>

<div data-wrapper="1" role="enum">

SNMP

</div>

<div data-wrapper="1" role="enum">

and to the

</div>

<div data-wrapper="1" role="enum">

SNMP::\$numeric_timeticks

</div>

<div data-wrapper="1" role="enum">

property.

</div>

<div data-wrapper="1" role="enum">

HexText

</div>

<div data-wrapper="1" role="enum">

When a value is printed as a hexadecimal string, also print its printable characters. Corresponds to the

</div>

<div data-wrapper="1" role="enum">

-OT

</div>

<div data-wrapper="1" role="enum">

command-line option of Net-

</div>

<div data-wrapper="1" role="enum">

SNMP

</div>

<div data-wrapper="1" role="enum">

and to the

</div>

<div data-wrapper="1" role="enum">

SNMP::\$print_hex_text

</div>

<div data-wrapper="1" role="enum">

property.

</div>

<div data-wrapper="1" role="enum">

DontPrintUnits

</div>

<div data-wrapper="1" role="enum">

Do not append the

</div>

<div data-wrapper="1" role="enum">

UNITS

</div>

<div data-wrapper="1" role="enum">

defined in the

</div>

<div data-wrapper="1" role="enum">

MIB

</div>

<div data-wrapper="1" role="enum">

to the value. Corresponds to the

</div>

<div data-wrapper="1" role="enum">

-OU

</div>

<div data-wrapper="1" role="enum">

command-line option of Net-

</div>

<div data-wrapper="1" role="enum">

SNMP

</div>

<div data-wrapper="1" role="enum">

and to the

</div>

<div data-wrapper="1" role="enum">

SNMP::\$dont_print_units

</div>

<div data-wrapper="1" role="enum">

property.

</div>

<div data-wrapper="1" role="enum">

ExtendedIndex

</div>

<div data-wrapper="1" role="enum">

Print table indexes in square brackets, like array indexes. For instance,

</div>

<div data-wrapper="1" role="enum">

ifDescr.1

</div>

<div data-wrapper="1" role="enum">

is printed as

</div>

<div data-wrapper="1" role="enum">

ifDescr\[1\]

</div>

<div data-wrapper="1" role="enum">

. Corresponds to the

</div>

<div data-wrapper="1" role="enum">

-OX

</div>

<div data-wrapper="1" role="enum">

command-line option of Net-

</div>

<div data-wrapper="1" role="enum">

SNMP

</div>

<div data-wrapper="1" role="enum">

and to the

</div>

<div data-wrapper="1" role="enum">

SNMP::\$extended_index

</div>

<div data-wrapper="1" role="enum">

property.

</div>

# See Also

<div data-wrapper="1" role="enum">

snmp_set_output_option

</div>

<div data-wrapper="1" role="enum">

Snmp\StringOutput

</div>

<div data-wrapper="1" role="enum">

Snmp\OidOutput

</div>

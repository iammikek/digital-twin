<!-- Source: PHP Documentation, php/doc-en, reference/snmp/snmp.mib.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="enum">

The Snmp\Mib enum lists the options that control how the Net-SNMP library parses MIB files. They are set with `snmp_set_mib_option`, and allow reading MIB files that do not strictly follow the SMI syntax.

</div>

# Enum synopsis

<div data-wrapper="1" role="enum">

Snmp

</div>

<div data-wrapper="1" role="enum">

Mib

</div>

<div data-wrapper="1" role="enum">

AllowUnderscores

</div>

<div data-wrapper="1" role="enum">

Allow the underscore character (

</div>

<div data-wrapper="1" role="enum">

\_

</div>

<div data-wrapper="1" role="enum">

) in

</div>

<div data-wrapper="1" role="enum">

MIB

</div>

<div data-wrapper="1" role="enum">

object names and other symbols. This is not valid

</div>

<div data-wrapper="1" role="enum">

SMI

</div>

<div data-wrapper="1" role="enum">

syntax, but some vendor

</div>

<div data-wrapper="1" role="enum">

MIB

</div>

<div data-wrapper="1" role="enum">

files use it. Corresponds to the

</div>

<div data-wrapper="1" role="enum">

-Pu

</div>

<div data-wrapper="1" role="enum">

command-line option and the

</div>

<div data-wrapper="1" role="enum">

mibAllowUnderline

</div>

<div data-wrapper="1" role="enum">

configuration token of Net-

</div>

<div data-wrapper="1" role="enum">

SNMP

</div>

<div data-wrapper="1" role="enum">

.

</div>

<div data-wrapper="1" role="enum">

CommentTerm

</div>

<div data-wrapper="1" role="enum">

Make every comment extend to the end of the line. Strictly speaking, a second

</div>

<div data-wrapper="1" role="enum">

--

</div>

<div data-wrapper="1" role="enum">

on the same line ends a comment, which is the default behaviour, but this breaks some

</div>

<div data-wrapper="1" role="enum">

MIB

</div>

<div data-wrapper="1" role="enum">

files. Corresponds to the

</div>

<div data-wrapper="1" role="enum">

-Pc

</div>

<div data-wrapper="1" role="enum">

command-line option and the

</div>

<div data-wrapper="1" role="enum">

commentToEOL

</div>

<div data-wrapper="1" role="enum">

configuration token of Net-

</div>

<div data-wrapper="1" role="enum">

SNMP

</div>

<div data-wrapper="1" role="enum">

.

</div>

<div data-wrapper="1" role="enum">

Replace

</div>

<div data-wrapper="1" role="enum">

If the same

</div>

<div data-wrapper="1" role="enum">

MIB

</div>

<div data-wrapper="1" role="enum">

object (parent name and sub-identifier) is defined more than once, use the definition that was read last. By default, the first definition is used, and later ones are discarded. Corresponds to the

</div>

<div data-wrapper="1" role="enum">

-PR

</div>

<div data-wrapper="1" role="enum">

command-line option and the

</div>

<div data-wrapper="1" role="enum">

mibReplaceWithLatest

</div>

<div data-wrapper="1" role="enum">

configuration token of Net-

</div>

<div data-wrapper="1" role="enum">

SNMP

</div>

<div data-wrapper="1" role="enum">

.

</div>

# See Also

<div data-wrapper="1" role="enum">

snmp_set_mib_option

</div>

<div data-wrapper="1" role="enum">

snmp_read_mib

</div>

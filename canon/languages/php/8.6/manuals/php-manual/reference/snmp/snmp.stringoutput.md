<!-- Source: PHP Documentation, php/doc-en, reference/snmp/snmp.stringoutput.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="enum">

The Snmp\StringOutput enum lists the formats in which the Net-SNMP library prints string values. It is accepted by `snmp_set_string_output_format` and SNMP::setStringOutputFormat.

</div>

<div data-wrapper="1" role="enum">

The format only applies to string values whose MIB object has no `DISPLAY-HINT`; values that have one are always printed according to it.

</div>

# Enum synopsis

<div data-wrapper="1" role="enum">

Snmp

</div>

<div data-wrapper="1" role="enum">

StringOutput

</div>

<div data-wrapper="1" role="enum">

Guess

</div>

<div data-wrapper="1" role="enum">

Print the string as text if it is printable, and as a hexadecimal string otherwise. This is the default.

</div>

<div data-wrapper="1" role="enum">

Ascii

</div>

<div data-wrapper="1" role="enum">

Always print the string as text. Corresponds to the

</div>

<div data-wrapper="1" role="enum">

-Oa

</div>

<div data-wrapper="1" role="enum">

command-line option of Net-

</div>

<div data-wrapper="1" role="enum">

SNMP

</div>

<div data-wrapper="1" role="enum">

.

</div>

<div data-wrapper="1" role="enum">

Hex

</div>

<div data-wrapper="1" role="enum">

Print the string as a hexadecimal string. This is ignored when the object has a

</div>

<div data-wrapper="1" role="enum">

DISPLAY-HINT

</div>

<div data-wrapper="1" role="enum">

. Corresponds to the

</div>

<div data-wrapper="1" role="enum">

-Ox

</div>

<div data-wrapper="1" role="enum">

command-line option of Net-

</div>

<div data-wrapper="1" role="enum">

SNMP

</div>

<div data-wrapper="1" role="enum">

.

</div>

# See Also

<div data-wrapper="1" role="enum">

snmp_set_string_output_format

</div>

<div data-wrapper="1" role="enum">

SNMP::setStringOutputFormat

</div>

<div data-wrapper="1" role="enum">

Snmp\Output

</div>

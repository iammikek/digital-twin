<!-- Source: PHP Documentation, php/doc-en, reference/wddx/functions/wddx-serialize-value.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

wddx_serialize_value

Serialize a single value into a WDDX packet

# Description

    string wddx_serialize_value(mixed $var, [string $comment])

Creates a WDDX packet from a single given value.

# Parameters

`var`  
The value to be serialized

`comment`  
An optional comment string that appears in the packet header.

# Return Values

Returns the WDDX packet, or `false` on error.

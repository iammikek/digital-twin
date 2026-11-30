<!-- Source: PHP Documentation, php/doc-en, reference/sodium/functions/sodium-compare.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

sodium_compare

Compare large numbers

# Description

    int sodium_compare(string $string1, string $string2)

Compare two strings as if they were arbitrary-length, unsigned little-endian integers, without side-channel leakage.

# Parameters

`string1`  
Left operand

`string2`  
Right operand

# Return Values

Returns `-1` if `string1` is less than `string2`.

Returns `1` if `string1` is greater than `string2`.

Returns `0` if both strings are equal.

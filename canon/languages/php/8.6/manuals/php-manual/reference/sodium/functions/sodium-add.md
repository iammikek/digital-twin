<!-- Source: PHP Documentation, php/doc-en, reference/sodium/functions/sodium-add.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

sodium_add

Add large numbers

# Description

    void sodium_add(string $string1, string $string2)

This adds the parameter `string2` to `string1`, overwriting the value stored in `string1`. This function assumes both parameters are binary strings that represent unsigned integers in little-endian byte order.

# Parameters

`string1`  
String representing an arbitrary-length unsigned integer in little-endian byte order. This parameter is passed by reference and will hold the sum of the two parameters.

`string2`  
String representing an arbitrary-length unsigned integer in little-endian byte order.

# Return Values

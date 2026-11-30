<!-- Source: PHP Documentation, php/doc-en, reference/sodium/functions/sodium-pad.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

sodium_pad

Add padding data

# Description

    string sodium_pad(string $string, int $block_size)

Right-pad a string to a desired length. Timing-safe.

# Parameters

`string`  
Unpadded string.

`block_size`  
The string will be padded until it is an even multiple of the block size.

# Return Values

Padded string.

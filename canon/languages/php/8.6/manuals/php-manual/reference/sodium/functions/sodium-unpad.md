<!-- Source: PHP Documentation, php/doc-en, reference/sodium/functions/sodium-unpad.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

sodium_unpad

Remove padding data

# Description

    string sodium_unpad(string $string, int $block_size)

Unpad a padded string. Timing-safe.

# Parameters

`string`  
Padded string.

`block_size`  
The block size for padding.

# Return Values

Unpadded string.

<!-- Source: PHP Documentation, php/doc-en, reference/mcrypt/functions/mcrypt-enc-is-block-mode.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mcrypt_enc_is_block_mode

Checks whether the opened mode outputs blocks

# Description

    bool mcrypt_enc_is_block_mode(resource $td)

Tells whether the opened mode outputs blocks (e.g. `true` for cbc and ecb, and `false` for cfb and stream).

# Parameters

`td`  
The encryption descriptor.

# Return Values

Returns `true` if the mode outputs blocks of bytes, or `false` if it outputs just bytes.

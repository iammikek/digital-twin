<!-- Source: PHP Documentation, php/doc-en, reference/mcrypt/functions/mcrypt-enc-is-block-algorithm-mode.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mcrypt_enc_is_block_algorithm_mode

Checks whether the encryption of the opened mode works on blocks

# Description

    bool mcrypt_enc_is_block_algorithm_mode(resource $td)

Tells whether the algorithm of the opened mode works on blocks (e.g. `false` for stream, and `true` for cbc, cfb, ofb)..

# Parameters

`td`  
The encryption descriptor.

# Return Values

Returns `true` if the mode is for use with block algorithms, otherwise it returns `false`.

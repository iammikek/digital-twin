<!-- Source: PHP Documentation, php/doc-en, reference/mcrypt/functions/mcrypt-enc-is-block-algorithm.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mcrypt_enc_is_block_algorithm

Checks whether the algorithm of the opened mode is a block algorithm

# Description

    bool mcrypt_enc_is_block_algorithm(resource $td)

Tells whether the algorithm of the opened mode is a block algorithm.

# Parameters

`td`  
The encryption descriptor.

# Return Values

Returns `true` if the algorithm is a block algorithm or `false` if it is a stream one.

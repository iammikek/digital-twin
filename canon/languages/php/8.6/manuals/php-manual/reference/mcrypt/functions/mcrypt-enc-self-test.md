<!-- Source: PHP Documentation, php/doc-en, reference/mcrypt/functions/mcrypt-enc-self-test.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mcrypt_enc_self_test

Runs a self test on the opened module

# Description

    int mcrypt_enc_self_test(resource $td)

This function runs the self test on the algorithm specified by the descriptor `td`.

# Parameters

`td`  
The encryption descriptor.

# Return Values

Returns `0` on success and a negative `int` on failure.

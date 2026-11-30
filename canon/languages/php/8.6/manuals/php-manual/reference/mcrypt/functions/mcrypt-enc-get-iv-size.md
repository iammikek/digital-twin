<!-- Source: PHP Documentation, php/doc-en, reference/mcrypt/functions/mcrypt-enc-get-iv-size.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mcrypt_enc_get_iv_size

Returns the size of the IV of the opened algorithm

# Description

    int mcrypt_enc_get_iv_size(resource $td)

This function returns the size of the IV of the algorithm specified by the encryption descriptor in bytes. An IV is used in cbc, cfb and ofb modes, and in some algorithms in stream mode.

# Parameters

`td`  
The encryption descriptor.

# Return Values

Returns the size of the IV, or 0 if the IV is ignored by the algorithm.

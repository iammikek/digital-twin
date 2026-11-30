<!-- Source: PHP Documentation, php/doc-en, reference/sodium/functions/sodium-crypto-secretstream-xchacha20poly1305-rekey.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

sodium_crypto_secretstream_xchacha20poly1305_rekey

Explicitly rotate the key in the secretstream state

# Description

    void sodium_crypto_secretstream_xchacha20poly1305_rekey(string $state)

Explicitly rotate the key in the secretstream state. Overwrites the value passed in.

# Parameters

`state`  
Secretstream state.

# Return Values

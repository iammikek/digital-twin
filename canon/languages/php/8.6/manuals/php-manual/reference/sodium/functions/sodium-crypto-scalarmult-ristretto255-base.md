<!-- Source: PHP Documentation, php/doc-en, reference/sodium/functions/sodium-crypto-scalarmult-ristretto255-base.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

sodium_crypto_scalarmult_ristretto255_base

Calculates the public key from a secret key

# Description

    string sodium_crypto_scalarmult_ristretto255_base(string $n)

Given a secret key, calculates the corresponding public key. Available as of libsodium 1.0.18.

# Parameters

`n`  
A secret key.

# Return Values

Returns the public key as a 32-byte `string`.

# See Also

sodium_crypto_scalarmult_ristretto255

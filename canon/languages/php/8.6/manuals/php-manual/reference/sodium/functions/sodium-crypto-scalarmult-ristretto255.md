<!-- Source: PHP Documentation, php/doc-en, reference/sodium/functions/sodium-crypto-scalarmult-ristretto255.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

sodium_crypto_scalarmult_ristretto255

Computes a shared secret

# Description

    string sodium_crypto_scalarmult_ristretto255(string $n, string $p)

Calculates scalar `n` times point `p`. Available as of libsodium 1.0.18.

# Parameters

`n`  
A scalar, which is typically a secret key.

`p`  
A point (x-coordinate), which is typically a public key.

# Return Values

Returns the resulting point as a 32-byte `string`.

# See Also

sodium_crypto_scalarmult_ristretto255_base

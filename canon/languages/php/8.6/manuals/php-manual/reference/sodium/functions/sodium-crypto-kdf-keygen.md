<!-- Source: PHP Documentation, php/doc-en, reference/sodium/functions/sodium-crypto-kdf-keygen.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

sodium_crypto_kdf_keygen

Generate a random root key for the KDF interface

# Description

    string sodium_crypto_kdf_keygen()

Generates a random key suitable for serving as the root key for `sodium_crypto_kdf_derive_from_key`.

# Parameters

# Return Values

A random 256-bit key.

<!-- Source: PHP Documentation, php/doc-en, reference/sodium/functions/sodium-crypto-aead-chacha20poly1305-ietf-keygen.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

sodium_crypto_aead_chacha20poly1305_ietf_keygen

Generate a random ChaCha20-Poly1305 (IETF) key.

# Description

    string sodium_crypto_aead_chacha20poly1305_ietf_keygen()

Generate a random key for use with `sodium_crypto_aead_chacha20poly1305_ietf_encrypt` and `sodium_crypto_aead_chacha20poly1305_ietf_decrypt`.

# Parameters

# Return Values

Returns a 256-bit random key.

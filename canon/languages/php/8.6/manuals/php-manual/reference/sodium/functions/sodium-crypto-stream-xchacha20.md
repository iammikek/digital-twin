<!-- Source: PHP Documentation, php/doc-en, reference/sodium/functions/sodium-crypto-stream-xchacha20.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

sodium_crypto_stream_xchacha20

Expands the key and nonce into a keystream of pseudorandom bytes

# Description

    string sodium_crypto_stream_xchacha20(int $length, string $nonce, string $key)

Expands the `key` and `nonce` into a keystream of pseudorandom bytes.

# Parameters

`length`  
Number of bytes desired.

`nonce`  
24-byte nonce.

`key`  
Key, possibly generated from `sodium_crypto_stream_xchacha20_keygen`.

# Return Values

Returns a pseudorandom stream that can be used with `sodium_crypto_stream_xchacha20_xor`.

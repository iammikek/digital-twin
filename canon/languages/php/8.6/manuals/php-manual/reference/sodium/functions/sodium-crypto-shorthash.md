<!-- Source: PHP Documentation, php/doc-en, reference/sodium/functions/sodium-crypto-shorthash.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

sodium_crypto_shorthash

Compute a short hash of a message and key

# Description

    string sodium_crypto_shorthash(string $message, string $key)

`sodium_crypto_shorthash` wraps a hash function called SipHash-2-4, which is ideal for implementing hash tables that are not susceptible to hash collision denial of service attacks (Hash-DoS).

SipHash-2-4 isn't a general purpose cryptographic hash function.

# Parameters

`message`  
The message to hash.

`key`  
The hash key.

# Return Values

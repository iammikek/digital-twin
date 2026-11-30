<!-- Source: PHP Documentation, php/doc-en, reference/sodium/functions/sodium-crypto-sign-secretkey.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

sodium_crypto_sign_secretkey

Extract the Ed25519 secret key from a keypair

# Description

    string sodium_crypto_sign_secretkey(string $key_pair)

Extract the Ed25519 secret key from a keypair

# Parameters

`key_pair`  
Ed25519 keypair (see: `sodium_crypto_sign_keypair`)

# Return Values

Ed25519 secret key

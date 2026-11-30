<!-- Source: PHP Documentation, php/doc-en, reference/sodium/functions/sodium-crypto-sign-publickey.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

sodium_crypto_sign_publickey

Extract the Ed25519 public key from a keypair

# Description

    string sodium_crypto_sign_publickey(string $key_pair)

Extract the Ed25519 public key from a keypair

# Parameters

`key_pair`  
Ed25519 keypair (see: `sodium_crypto_sign_keypair`)

# Return Values

Ed25519 public key

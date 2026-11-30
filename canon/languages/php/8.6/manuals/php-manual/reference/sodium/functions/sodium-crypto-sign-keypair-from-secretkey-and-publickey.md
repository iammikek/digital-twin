<!-- Source: PHP Documentation, php/doc-en, reference/sodium/functions/sodium-crypto-sign-keypair-from-secretkey-and-publickey.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

sodium_crypto_sign_keypair_from_secretkey_and_publickey

Join a secret key and public key together

# Description

    string sodium_crypto_sign_keypair_from_secretkey_and_publickey(string $secret_key, string $public_key)

Join a secret key and public key together.

# Parameters

`secret_key`  
Ed25519 secret key

`public_key`  
Ed25519 public key

# Return Values

Keypair

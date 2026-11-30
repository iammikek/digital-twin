<!-- Source: PHP Documentation, php/doc-en, reference/sodium/functions/sodium-crypto-box-keypair-from-secretkey-and-publickey.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

sodium_crypto_box_keypair_from_secretkey_and_publickey

Create a unified keypair string from a secret key and public key

# Description

    string sodium_crypto_box_keypair_from_secretkey_and_publickey(string $secret_key, string $public_key)

This function exists to satisfy the API requirements of e.g. `crypto_box`. Pass in one party's secret key and the other's public key, and you will obtain a "keypair" for your conversation.

# Parameters

`secret_key`  
Secret key.

`public_key`  
Public key.

# Return Values

X25519 Keypair.

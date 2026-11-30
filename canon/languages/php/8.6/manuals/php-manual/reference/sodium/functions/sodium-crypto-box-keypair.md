<!-- Source: PHP Documentation, php/doc-en, reference/sodium/functions/sodium-crypto-box-keypair.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

sodium_crypto_box_keypair

Randomly generate a secret key and a corresponding public key

# Description

    string sodium_crypto_box_keypair()

Generates a secret key and a public key as one string.

To get the secret key out of this unified keypair string, see `sodium_crypto_box_secretkey`. To get the public key out of this unified keypair string, see `sodium_crypto_box_publickey`.

# Parameters

# Return Values

One string containing both the X25519 secret key and corresponding X25519 public key.

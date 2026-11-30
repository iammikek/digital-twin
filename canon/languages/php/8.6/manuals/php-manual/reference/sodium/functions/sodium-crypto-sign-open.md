<!-- Source: PHP Documentation, php/doc-en, reference/sodium/functions/sodium-crypto-sign-open.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

sodium_crypto_sign_open

Check that the signed message has a valid signature

# Description

    string sodium_crypto_sign_open(string $signed_message, string $public_key)

Verify the signature attached to a message and return the message

# Parameters

`signed_message`  
A message signed with `sodium_crypto_sign`

`public_key`  
An Ed25519 public key

# Return Values

Returns the original signed message on success, .

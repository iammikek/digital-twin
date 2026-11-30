<!-- Source: PHP Documentation, php/doc-en, reference/sodium/functions/sodium-crypto-sign-detached.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

sodium_crypto_sign_detached

Sign the message

# Description

    string sodium_crypto_sign_detached(string $message, string $secret_key)

Sign a message with a secret key, that can be verified by the corresponding public key. This function returns a detached signature.

# Parameters

`message`  
Message to sign.

`secret_key`  
Secret key. See `sodium_crypto_sign_secretkey`

# Return Values

Cryptographic signature.

<!-- Source: PHP Documentation, php/doc-en, reference/sodium/functions/sodium-crypto-sign.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

sodium_crypto_sign

Sign a message

# Description

    string sodium_crypto_sign(string $message, string $secret_key)

Sign a message with a secret key, that can be verified by the corresponding public key. This function attaches the signature to the message. See `sodium_crypto_sign_detached` for detached signatures.

# Parameters

`message`  
Message to sign.

`secret_key`  
Secret key. See `sodium_crypto_sign_secretkey`

# Return Values

Signed message (not encrypted).

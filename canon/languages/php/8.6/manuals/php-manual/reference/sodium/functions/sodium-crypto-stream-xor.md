<!-- Source: PHP Documentation, php/doc-en, reference/sodium/functions/sodium-crypto-stream-xor.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

sodium_crypto_stream_xor

Encrypt a message without authentication

# Description

    string sodium_crypto_stream_xor(string $message, string $nonce, string $key)

This function encrypts a message with XSalsa20, but does not provide any ciphertext guarantees about the plaintext.

# Parameters

`message`  
The message to encrypt

`nonce`  
A number that must be only used once, per message. 24 bytes long. This is a large enough bound to generate randomly (i.e. `random_bytes`).

`key`  
Encryption key (256-bit).

# Return Values

Encrypted message.

<!-- Source: PHP Documentation, php/doc-en, reference/sodium/functions/sodium-crypto-aead-aegis128l-encrypt.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

sodium_crypto_aead_aegis128l_encrypt

Encrypt then authenticate a message with AEGIS-128L

# Description

    string sodium_crypto_aead_aegis128l_encrypt(string $message, string $additional_data, string $nonce, string $key)

Encrypt then authenticate a message with AEGIS-128L.

# Parameters

`message`  
The plaintext message to encrypt.

`additional_data`  
Additional, authenticated data. This is used in the verification of the authentication tag appended to the ciphertext, but it is not encrypted or stored in the ciphertext.

`nonce`  
A number that must be only used once, per message.

`key`  
Encryption key (128-bit).

# Return Values

Returns the ciphertext and authentication tag as a string of raw binary bytes.

# See Also

sodium_crypto_aead_aegis128l_decrypt

sodium_crypto_aead_aegis128l_keygen

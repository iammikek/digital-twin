<!-- Source: PHP Documentation, php/doc-en, reference/sodium/functions/sodium-crypto-secretbox-open.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

sodium_crypto_secretbox_open

Authenticated shared-key decryption

# Description

    string sodium_crypto_secretbox_open(string $ciphertext, string $nonce, string $key)

Decrypt an encrypted message with a symmetric (shared) key.

# Parameters

`ciphertext`  
Must be in the format provided by `sodium_crypto_secretbox` (ciphertext and tag, concatenated).

`nonce`  
A number that must be only used once, per message. 24 bytes long. This is a large enough bound to generate randomly (i.e. `random_bytes`).

`key`  
Encryption key (256-bit).

# Return Values

The decrypted string on success.

# Errors/Exceptions

- If `nonce` has a length of bytes different than [`SODIUM_CRYPTO_SECRETBOX_NONCEBYTES`](#constant.sodium-crypto-secretbox-noncebytes) (24 bytes), a `SodiumException` will be thrown.

- If `key` has a length of bytes different than [`SODIUM_CRYPTO_SECRETBOX_KEYBYTES`](#constant.sodium-crypto-secretbox-keybytes) (32 bytes), a `SodiumException` will be thrown.

# Examples

<div class="example">

<div class="title">

`sodium_crypto_secretbox_open` example

</div>

```
<?php
// The $key must be kept confidential
$key = random_bytes(SODIUM_CRYPTO_SECRETBOX_KEYBYTES);
// Do not reuse $nonce with the same key
$nonce = random_bytes(SODIUM_CRYPTO_SECRETBOX_NONCEBYTES);
$ciphertext = sodium_crypto_secretbox('message to be encrypted', $nonce, $key);

// The same nonce and key are required to decrypt the $ciphertext
$plaintext = sodium_crypto_secretbox_open($ciphertext, $nonce, $key);
if ($plaintext !== false) {
    echo $plaintext . PHP_EOL;
}
?>

   
```

    message to be encrypted

       

</div>

# See Also

sodium_crypto_secretbox

sodium_crypto_secretbox_keygen

random_bytes

<!-- Source: PHP Documentation, php/doc-en, reference/openssl/functions/openssl-pbkdf2.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

openssl_pbkdf2

Generates a PKCS5 v2 PBKDF2 string

# Description

    string openssl_pbkdf2(string $password, string $salt, int $key_length, int $iterations, [string $digest_algo = "sha1"])

`openssl_pbkdf2` computes PBKDF2 (Password-Based Key Derivation Function 2), a key derivation function defined in PKCS5 v2.

# Parameters

`password`  
Password from which the derived key is generated.

`salt`  
PBKDF2 recommends a cryptographic salt of at least 128 bits (16 bytes).

`key_length`  
Length of desired output key.

`iterations`  
The number of iterations desired. As of 2026, OWASP recommends 600,000 iterations for HMAC-SHA256 and 220,000 for HMAC-SHA512.

`digest_algo`  
Optional hash or digest algorithm from `openssl_get_md_methods`. Defaults to SHA-1. It is recommended to set it to SHA-256 or SHA-512.

# Return Values

Returns raw binary string.

# Examples

<div class="example">

<div class="title">

openssl_pbkdf2() example

</div>

```
<?php
$password = 'password';
$salt = openssl_random_pseudo_bytes(16);
$keyLength = 20;
$iterations = 600000;
$generated_key = openssl_pbkdf2($password, $salt, $keyLength, $iterations, 'sha256');
echo bin2hex($generated_key)."\n";
echo base64_encode($generated_key)."\n";
?>

    
```

</div>

# See Also

`hash_pbkdf2`, `openssl_get_md_methods`

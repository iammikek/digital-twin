<!-- Source: PHP Documentation, php/doc-en, reference/openssl/functions/openssl-password-verify.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

openssl_password_verify

Verify a password against a hash using OpenSSL's Argon2 implementation

# Description

    bool openssl_password_verify(string $algo, string $password, string $hash)

Verifies that a password matches a hash created by `openssl_password_hash`.

This function is only available when PHP is compiled with OpenSSL support that includes Argon2 (`HAVE_OPENSSL_ARGON2`).

# Parameters

`algo`  
The password hashing algorithm. Supported values: `"argon2id"` and `"argon2i"`.

`password`  
The user's password.

`hash`  
A hash created by `openssl_password_hash`.

# Return Values

Returns `true` if the password and hash match, or `false` otherwise.

# Errors/Exceptions

Throws a `ValueError` if `algo` is not one of the supported values (`"argon2i"` or `"argon2id"`).

# Changelog

| Version | Description     |
|---------|-----------------|
| 8.4.0   | Function added. |

# Examples

<div class="example">

<div class="title">

`openssl_password_verify` example

</div>

```
<?php
$hash = openssl_password_hash('argon2id', 'my-secret-password');

if (openssl_password_verify('argon2id', 'my-secret-password', $hash)) {
    echo 'Password matches.';
} else {
    echo 'Password does not match.';
}
?>

   
```

</div>

# See Also

`openssl_password_hash`, `password_verify`

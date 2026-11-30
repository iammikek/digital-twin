<!-- Source: PHP Documentation, php/doc-en, reference/password/functions/password-verify.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

password_verify

Verifies that a password matches a hash

# Description

    bool password_verify(string $password, string $hash)

Verifies that the given hash matches the given password. `password_verify` is compatible with `crypt`. Therefore, password hashes created by `crypt` can be used with `password_verify`.

Note that `password_hash` returns the algorithm, cost and salt as part of the returned hash. Therefore, all information that's needed to verify the hash is included in it. This allows the verify function to verify the hash without needing separate storage for the salt or algorithm information.

This function is safe against timing attacks.

# Parameters

`password`  

`hash`  

# Return Values

Returns `true` if the password and hash match, or `false` otherwise.

# Examples

<div class="example">

<div class="title">

`password_verify` example

</div>

This is a simplified example; it is recommended to rehash a correct password if necessary; see `password_needs_rehash` for an example.

```
<?php
// See the password_hash() example to see where this came from.
$hash = '$2y$12$4Umg0rCJwMswRw/l.SwHvuQV01coP0eWmGzd61QH2RvAOMANUBGC.';

if (password_verify('rasmuslerdorf', $hash)) {
    echo 'Password is valid!';
} else {
    echo 'Invalid password.';
}
?>

    
```

    Password is valid!

        

</div>

# See Also

`password_needs_rehash`, `password_hash`, `sodium_crypto_pwhash_str_verify`

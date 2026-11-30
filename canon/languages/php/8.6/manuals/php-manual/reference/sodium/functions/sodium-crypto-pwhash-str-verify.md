<!-- Source: PHP Documentation, php/doc-en, reference/sodium/functions/sodium-crypto-pwhash-str-verify.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

sodium_crypto_pwhash_str_verify

Verifies that a password matches a hash

# Description

    bool sodium_crypto_pwhash_str_verify(string $hash, string $password)

Checks that a password hash created using `sodium_crypto_pwhash_str` matches a given plain-text password. Note that the parameters are in the opposite order to the same parameters in the similar `password_verify` function.

# Parameters

`hash`  

`password`  

# Return Values

Returns `true` if the password and hash match, or `false` otherwise.

# Notes

> [!NOTE]
> Hashes are calculated using the Argon2ID algorithm, providing resistance to both GPU and side-channel attacks.

# See Also

sodium_crypto_pwhash_str

password_hash

password_verify

<!-- Source: PHP Documentation, php/doc-en, reference/password/functions/password-needs-rehash.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

password_needs_rehash

Checks if the given hash matches the given options

# Description

    bool password_needs_rehash(string $hash, string $algo, [array $options = []])

This function checks to see if the supplied hash implements the algorithm and options provided. If not, it is assumed that the hash needs to be rehashed.

# Parameters

`hash`  

`algo`  

`options`  

# Return Values

Returns `true` if the hash should be rehashed to match the given `algo` and `options`, or `false` otherwise.

# Changelog

| Version | Description |
|----|----|
| 7.4.0 | The `algo` parameter expects a `string` now, but still accepts `int`s for backward compatibility. |

# Examples

<div class="example">

<div class="title">

Usage of `password_needs_rehash`

</div>

```
<?php

$password = 'rasmuslerdorf';
$hash = '$2y$12$4Umg0rCJwMswRw/l.SwHvuQV01coP0eWmGzd61QH2RvAOMANUBGC.';

$algorithm = PASSWORD_BCRYPT;
// bcrypt's cost parameter can change over time as hardware improves
$options = ['cost' => 13];

// Verify stored hash against plain-text password
if (password_verify($password, $hash)) {
    // Check if either the algorithm or the options have changed
    if (password_needs_rehash($hash, $algorithm, $options)) {
        // If so, create a new hash, and replace the old one
        $newHash = password_hash($password, $algorithm, $options);

        // Update the user record with the $newHash
    }

    // Perform the login.
}
?>

    
```

</div>

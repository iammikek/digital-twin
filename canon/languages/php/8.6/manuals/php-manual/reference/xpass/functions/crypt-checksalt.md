<!-- Source: PHP Documentation, php/doc-en, reference/xpass/functions/crypt-checksalt.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

crypt_checksalt

Validate a crypt setting string

# Description

    string crypt_checksalt(string $salt)

Checks the salt string against the system configuration and reports whether the hashing method and parameters it specifies are acceptable. It is intended to be used to determine whether the user's passphrase should be re-hashed using the currently preferred hashing method.

# Parameters

`salt`  
Salt string to check.

# Return Values

Returns one of the `CRYPT_SALT_*` as an `int`.

# Examples

<div class="example">

<div class="title">

A `crypt_checksalt` example

</div>

```
<?php
// Generate a salt for a legacy method
$salt = crypt_gensalt(CRYPT_PREFIX_STD_DES);
// Check the salt
$test = crypt_checksalt($salt);
var_dump($test === CRYPT_SALT_METHOD_LEGACY);

// Generate a salt for default method
$salt = crypt_gensalt();
// Check the salt
$test = crypt_checksalt($salt);
var_dump($test === CRYPT_SALT_OK);
?>

   
```

    bool(true)
    bool(true)

       

</div>

# See Also

crypt_gensalt

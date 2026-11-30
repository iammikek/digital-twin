<!-- Source: PHP Documentation, php/doc-en, reference/sodium/functions/sodium-crypto-secretbox-keygen.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

sodium_crypto_secretbox_keygen

Generate random key for sodium_crypto_secretbox

# Description

    string sodium_crypto_secretbox_keygen()

Generate a key for use with `sodium_crypto_secretbox` and `sodium_crypto_secretbox_open`.

# Parameters

# Return Values

Returns the generated string of cryptographically secure random bytes.

# Examples

<div class="example">

<div class="title">

`sodium_crypto_secretbox_keygen` example

</div>

```
<?php
$key = sodium_crypto_secretbox_keygen();
var_dump( sodium_bin2hex( $key ) );
?>

    
```

    string(64) "88bd1dc51ec81984f3ddc5a8f59a3d95b647e2da3e879f1b9ceb0abd89e7286c"

        

</div>

<div class="example">

<div class="title">

Comparing `sodium_crypto_secretbox_keygen` with `random_bytes`

</div>

```
<?php
$key = sodium_crypto_secretbox_keygen();
$bytes = random_bytes( SODIUM_CRYPTO_SECRETBOX_KEYBYTES );
var_dump( mb_strlen( $key, '8bit' ) === mb_strlen( $bytes, '8bit' ) );
?>

    
```

    bool(true)

        

</div>

# See Also

sodium_bin2hex

random_bytes

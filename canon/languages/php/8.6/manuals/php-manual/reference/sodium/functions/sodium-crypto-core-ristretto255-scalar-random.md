<!-- Source: PHP Documentation, php/doc-en, reference/sodium/functions/sodium-crypto-core-ristretto255-scalar-random.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

sodium_crypto_core_ristretto255_scalar_random

Generates a random key

# Description

    string sodium_crypto_core_ristretto255_scalar_random()

Generates a random key. Available as of libsodium 1.0.18.

# Parameters

# Return Values

Returns a 32-byte random `string`.

# Examples

<div class="example">

<div class="title">

`sodium_crypto_core_ristretto255_scalar_random` example

</div>

```
<?php

$foo = sodium_crypto_core_ristretto255_scalar_random();
$bar = sodium_crypto_core_ristretto255_scalar_random();

$value = sodium_crypto_core_ristretto255_scalar_add($foo, $bar);
$value = sodium_crypto_core_ristretto255_scalar_sub($value, $bar);

var_dump(hash_equals($foo, $value));
?>

   
```

    bool(true)

       

</div>

# See Also

sodium_crypto_core_ristretto255_scalar_add

sodium_crypto_core_ristretto255_scalar_sub

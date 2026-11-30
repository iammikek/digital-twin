<!-- Source: PHP Documentation, php/doc-en, reference/sodium/functions/sodium-crypto-core-ristretto255-scalar-invert.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

sodium_crypto_core_ristretto255_scalar_invert

Inverts a scalar value

# Description

    string sodium_crypto_core_ristretto255_scalar_invert(string $s)

Inverts a scalar value. Available as of libsodium 1.0.18.

# Parameters

`s`  
Scalar value.

# Return Values

# Examples

<div class="example">

<div class="title">

`sodium_crypto_core_ristretto255_scalar_invert` example

</div>

```
<?php

$foo = sodium_crypto_core_ristretto255_scalar_random();

$inverted = sodium_crypto_core_ristretto255_scalar_invert($foo);
$reInverted = sodium_crypto_core_ristretto255_scalar_invert($inverted);

var_dump(hash_equals($foo, $reInverted));
?>

   
```

    bool(true)

       

</div>

# See Also

sodium_crypto_core_ristretto255_scalar_random

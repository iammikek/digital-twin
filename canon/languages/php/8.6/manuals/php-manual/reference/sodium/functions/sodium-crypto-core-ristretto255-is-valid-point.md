<!-- Source: PHP Documentation, php/doc-en, reference/sodium/functions/sodium-crypto-core-ristretto255-is-valid-point.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

sodium_crypto_core_ristretto255_is_valid_point

Determines if a point on the ristretto255 curve

# Description

    bool sodium_crypto_core_ristretto255_is_valid_point(string $s)

Determines if a point on the ristretto255 curve, in canonical form, on the main subgroup, and that the point doesn't have a small order. Available as of libsodium 1.0.18.

# Parameters

`s`  
An Elliptic-curve point.

# Return Values

Returns `true` if `s` is on the ristretto255 curve, `false` otherwise.

# Examples

<div class="example">

<div class="title">

`sodium_crypto_core_ristretto255_is_valid_point` example

</div>

```
<?php

$foo = sodium_crypto_core_ristretto255_scalar_random();
$bar = sodium_crypto_scalarmult_ristretto255_base($foo);

var_dump(sodium_crypto_core_ristretto255_is_valid_point($bar));
?>

   
```

    bool(true)

       

</div>

# See Also

sodium_crypto_core_ristretto255_scalar_random

sodium_crypto_scalarmult_ristretto255_base

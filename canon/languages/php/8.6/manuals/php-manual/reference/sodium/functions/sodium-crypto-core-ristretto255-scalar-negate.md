<!-- Source: PHP Documentation, php/doc-en, reference/sodium/functions/sodium-crypto-core-ristretto255-scalar-negate.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

sodium_crypto_core_ristretto255_scalar_negate

Negates a scalar value

# Description

    string sodium_crypto_core_ristretto255_scalar_negate(string $s)

Negates a scalar value. Available as of libsodium 1.0.18.

# Parameters

`s`  
Scalar value.

# Return Values

# Examples

<div class="example">

<div class="title">

`sodium_crypto_core_ristretto255_scalar_negate` example

</div>

```
<?php

$foo = sodium_crypto_core_ristretto255_scalar_random();

$negate = sodium_crypto_core_ristretto255_scalar_negate($foo);
$reNegate = sodium_crypto_core_ristretto255_scalar_negate($negate);

var_dump(hash_equals($foo, $reNegate));
?>

   
```

    bool(true)

       

</div>

# See Also

sodium_crypto_core_ristretto255_scalar_random

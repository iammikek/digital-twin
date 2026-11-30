<!-- Source: PHP Documentation, php/doc-en, reference/sodium/functions/sodium-crypto-core-ristretto255-sub.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

sodium_crypto_core_ristretto255_sub

Subtracts an element

# Description

    string sodium_crypto_core_ristretto255_sub(string $p, string $q)

Subtracts an element `q` from `p`. Available as of libsodium 1.0.18.

# Parameters

`p`  
An element.

`q`  
An element.

# Return Values

# Examples

<div class="example">

<div class="title">

`sodium_crypto_core_ristretto255_sub` example

</div>

```
<?php

$foo = sodium_crypto_core_ristretto255_random();
$bar = sodium_crypto_core_ristretto255_random();

$value = sodium_crypto_core_ristretto255_add($foo, $bar);
$value = sodium_crypto_core_ristretto255_sub($value, $bar);

var_dump(hash_equals($foo, $value));
?>

   
```

    bool(true)

       

</div>

# See Also

sodium_crypto_core_ristretto255_random

sodium_crypto_core_ristretto255_add

<!-- Source: PHP Documentation, php/doc-en, reference/gmp/functions/gmp-pow.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gmp_pow

Raise number into power

# Description

    GMP gmp_pow(GMP $num, int $exponent)

Raise `num` into power `exponent`.

# Parameters

`num`  
The base number.

`exponent`  
The positive power to raise the `num`.

# Return Values

The new (raised) number, as a GMP number. The case of `0^0` yields 1.

# Errors/Exceptions

Throws a ValueError if `exponent` is negative.

Prior to PHP 8.0.0, an `E_WARNING` was raised instead.

# Examples

<div class="example">

<div class="title">

`gmp_pow` example

</div>

```
<?php
$pow1 = gmp_pow("2", 31);
echo gmp_strval($pow1) . "\n";
$pow2 = gmp_pow("0", 0);
echo gmp_strval($pow2) . "\n";
?>

    
```

    2147483648
    1

        

</div>

<!-- Source: PHP Documentation, php/doc-en, reference/gmp/functions/gmp-powm.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gmp_powm

Raise number into power with modulo

# Description

    GMP gmp_powm(GMP $num, GMP $exponent, GMP $modulus)

Calculate (`num` raised into power `exponent`) modulo `modulus`.

# Parameters

`num`  
The base number.

`exponent`  
The positive power to raise the `num`.

`modulus`  
The modulo.

# Return Values

The new (raised) number, as a GMP number.

# Errors/Exceptions

Throws a ValueError if `exponent` is negative.

Throws a DivisionByZeroError if `modulus` is `0`.

Prior to PHP 8.0.0, an `E_WARNING` was raised instead.

# Examples

<div class="example">

<div class="title">

`gmp_powm` example

</div>

```
<?php
$pow1 = gmp_powm("2", "31", "2147483649");
echo gmp_strval($pow1) . "\n";
?>

    
```

    2147483648

        

</div>

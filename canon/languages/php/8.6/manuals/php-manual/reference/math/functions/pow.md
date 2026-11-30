<!-- Source: PHP Documentation, php/doc-en, reference/math/functions/pow.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

pow

Exponential expression

# Description

    int pow(mixed $num, mixed $exponent)

Returns `num` raised to the power of `exponent`.

> [!NOTE]
> It is possible to use the [\*\*](#language.operators.arithmetic) operator instead.

# Parameters

`num`  
The base to use

`exponent`  
The exponent

# Return Values

`num` raised to the power of `exponent`. If both arguments are non-negative integers and the result can be represented as an integer, the result will be returned with `int` type, otherwise it will be returned as a `float`.

PHP-Extensions may override the behaviour of this operation and make it return an object.

# Changelog

| Version | Description                                             |
|---------|---------------------------------------------------------|
| 8.4.0   | Raising `0` to a negative `exponent` is now deprecated. |

# Examples

<div class="example">

<div class="title">

Some examples of `pow`

</div>

```
<?php

var_dump(pow(2, 8)); // int(256)
echo pow(-1, 20), PHP_EOL; // 1
echo pow(0, 0), PHP_EOL; // 1
echo pow(10, -1), PHP_EOL; // 0.1

echo pow(-1, 5.5), PHP_EOL; // NAN
?>

    
```

</div>

<div class="example">

<div class="title">

Examples of `pow` With GMP Extension Object

</div>

```
<?php
var_dump(pow(new GMP("3"), new GMP("2"))); // object(GMP)
?>

    
```

</div>

# Notes

> [!NOTE]
> This function will convert all input to a number, even non-scalar values, which could lead to *weird* results.

# See Also

Exponentiation operator [`**`](#language.operators.arithmetic), `fpow`, `exp`, `sqrt`, `bcpow`, `gmp_pow`

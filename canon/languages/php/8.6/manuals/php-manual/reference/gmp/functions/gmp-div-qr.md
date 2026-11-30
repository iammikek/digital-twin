<!-- Source: PHP Documentation, php/doc-en, reference/gmp/functions/gmp-div-qr.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gmp_div_qr

Divide numbers and get quotient and remainder

# Description

    array gmp_div_qr(GMP $num1, GMP $num2, [int $rounding_mode = GMP_ROUND_ZERO])

The function divides `num1` by `num2`.

# Parameters

`num1`  
The number being divided.

`num2`  
The number that `num1` is being divided by.

`rounding_mode`  
See the `gmp_div_q` function for description of the `rounding_mode` argument.

# Return Values

Returns an `array`, with the first element being `[n/d]` (the integer result of the division) and the second being `(n - [n/d] * d)` (the remainder of the division).

# Errors/Exceptions

Throws a DivisionByZeroError if `num2` is `0`.

Prior to PHP 8.0.0, an `E_WARNING` was raised instead.

# Examples

<div class="example">

<div class="title">

Division of GMP numbers

</div>

```
<?php
$a = gmp_init("0x41682179fbf5");
$res = gmp_div_qr($a, "0xDEFE75");
printf("Result is: q - %s, r - %s",
       gmp_strval($res[0]), gmp_strval($res[1]));
?>

    
```

</div>

# See Also

`gmp_div_q`, `gmp_div_r`

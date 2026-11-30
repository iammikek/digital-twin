<!-- Source: PHP Documentation, php/doc-en, reference/gmp/functions/gmp-div-r.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gmp_div_r

Remainder of the division of numbers

# Description

    GMP gmp_div_r(GMP $num1, GMP $num2, [int $rounding_mode = GMP_ROUND_ZERO])

Calculates remainder of the integer division of `num1` by `num2`. The remainder has the sign of the `num1` argument, if not zero.

# Parameters

`num1`  
The number being divided.

`num2`  
The number that `num1` is being divided by.

`rounding_mode`  
See the `gmp_div_q` function for description of the `rounding_mode` argument.

# Return Values

The remainder, as a GMP number.

# Errors/Exceptions

Throws a DivisionByZeroError if `num2` is `0`.

Prior to PHP 8.0.0, an `E_WARNING` was raised instead.

# Examples

<div class="example">

<div class="title">

`gmp_div_r` example

</div>

```
<?php
$div = gmp_div_r("105", "20");
echo gmp_strval($div) . "\n";
?>

    
```

    5

        

</div>

# See Also

`gmp_div_q`, `gmp_div_qr`

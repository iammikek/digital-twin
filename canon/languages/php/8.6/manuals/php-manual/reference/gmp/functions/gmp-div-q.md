<!-- Source: PHP Documentation, php/doc-en, reference/gmp/functions/gmp-div-q.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gmp_div_q

Divide numbers

# Description

    GMP gmp_div_q(GMP $num1, GMP $num2, [int $rounding_mode = GMP_ROUND_ZERO])

Divides `num1` by `num2` and returns the integer result.

# Parameters

`num1`  
The number being divided.

`num2`  
The number that `num1` is being divided by.

`rounding_mode`  
The result rounding is defined by the `rounding_mode`, which can have the following values:

- `GMP_ROUND_ZERO`: The result is truncated towards 0.

- `GMP_ROUND_PLUSINF`: The result is rounded towards `+infinity`.

- `GMP_ROUND_MINUSINF`: The result is rounded towards `-infinity`.

# Return Values

# Errors/Exceptions

Throws a DivisionByZeroError if `num2` is `0`.

Prior to PHP 8.0.0, an `E_WARNING` was raised instead.

# Examples

<div class="example">

<div class="title">

`gmp_div_q` example

</div>

```
<?php
$div1 = gmp_div_q("100", "5");
echo gmp_strval($div1) . "\n";

$div2 = gmp_div_q("1", "3");
echo gmp_strval($div2) . "\n";

$div3 = gmp_div_q("1", "3", GMP_ROUND_PLUSINF);
echo gmp_strval($div3) . "\n";

$div4 = gmp_div_q("-1", "4", GMP_ROUND_PLUSINF);
echo gmp_strval($div4) . "\n";

$div5 = gmp_div_q("-1", "4", GMP_ROUND_MINUSINF);
echo gmp_strval($div5) . "\n";
?>

    
```

    20
    0
    1
    0
    -1

        

</div>

# Notes

> [!NOTE]
> This function can also be called as `gmp_div`.

# See Also

`gmp_div_r`, `gmp_div_qr`

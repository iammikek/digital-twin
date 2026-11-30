<!-- Source: PHP Documentation, php/doc-en, reference/gmp/functions/gmp-divexact.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gmp_divexact

Exact division of numbers

# Description

    GMP gmp_divexact(GMP $num1, GMP $num2)

Divides `num1` by `num2`, using fast "exact division" algorithm. This function produces correct results only when it is known in advance that `num2` divides `num1`.

# Parameters

`num1`  
The number being divided.

`num2`  
The number that `num1` is being divided by.

# Return Values

# Errors/Exceptions

Throws a DivisionByZeroError if `num2` is `0`.

Prior to PHP 8.0.0, an `E_WARNING` was raised instead.

# Examples

<div class="example">

<div class="title">

`gmp_divexact` example

</div>

```
<?php
$div1 = gmp_divexact("10", "2");
echo gmp_strval($div1) . "\n";

$div2 = gmp_divexact("10", "3"); // bogus result
echo gmp_strval($div2) . "\n";
?>

    
```

    5
    2863311534

        

</div>

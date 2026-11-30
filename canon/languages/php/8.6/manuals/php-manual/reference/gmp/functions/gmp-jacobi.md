<!-- Source: PHP Documentation, php/doc-en, reference/gmp/functions/gmp-jacobi.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gmp_jacobi

Jacobi symbol

# Description

    int gmp_jacobi(GMP $num1, GMP $num2)

Computes [Jacobi symbol](https://primes.utm.edu/glossary/page.php?sort=JacobiSymbol) of `num1` and `num2`. `num2` should be odd and must be positive.

# Parameters

`num1`  

`num2`  
Should be odd and must be positive.

# Return Values

Returns the Jacobi symbol of `num1` and `num2`: `1`, `-1`, or `0`.

# Examples

<div class="example">

<div class="title">

`gmp_jacobi` example

</div>

```
<?php
echo gmp_jacobi("1", "3") . "\n";
echo gmp_jacobi("2", "3") . "\n";
?>

    
```

    1
    -1

        

</div>

# See Also

gmp_kronecker

gmp_legendre

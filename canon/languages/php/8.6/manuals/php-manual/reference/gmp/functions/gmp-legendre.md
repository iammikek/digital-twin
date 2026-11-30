<!-- Source: PHP Documentation, php/doc-en, reference/gmp/functions/gmp-legendre.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gmp_legendre

Legendre symbol

# Description

    int gmp_legendre(GMP $num1, GMP $num2)

Compute the [ Legendre symbol](https://primes.utm.edu/glossary/page.php?sort=LegendreSymbol) of `num1` and `num2`. `num2` should be odd and must be positive.

# Parameters

`num1`  

`num2`  
Should be odd and must be positive.

# Return Values

Returns the Legendre symbol of `num1` and `num2`: `1`, `-1`, or `0`.

# Examples

<div class="example">

<div class="title">

`gmp_legendre` example

</div>

```
<?php
echo gmp_legendre("1", "3") . "\n";
echo gmp_legendre("2", "3") . "\n";
?>

    
```

    1
    -1

        

</div>

# See Also

gmp_jacobi

gmp_kronecker

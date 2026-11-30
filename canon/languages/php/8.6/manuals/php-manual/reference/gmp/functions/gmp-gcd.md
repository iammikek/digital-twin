<!-- Source: PHP Documentation, php/doc-en, reference/gmp/functions/gmp-gcd.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gmp_gcd

Calculate GCD

# Description

    GMP gmp_gcd(GMP $num1, GMP $num2)

Calculate greatest common divisor of `num1` and `num2`. The result is always positive even if either of, or both, input operands are negative.

# Parameters

`num1`  

`num2`  

# Return Values

A positive GMP number that divides into both `num1` and `num2`.

# Examples

<div class="example">

<div class="title">

`gmp_gcd` example

</div>

```
<?php
$gcd = gmp_gcd("12", "21");
echo gmp_strval($gcd) . "\n";
?>

    
```

    3

        

</div>

# See Also

gmp_lcm

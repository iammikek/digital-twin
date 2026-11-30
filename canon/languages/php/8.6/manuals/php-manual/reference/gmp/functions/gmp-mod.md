<!-- Source: PHP Documentation, php/doc-en, reference/gmp/functions/gmp-mod.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gmp_mod

Modulo operation

# Description

    GMP gmp_mod(GMP $num1, GMP $num2)

Calculates `num1` modulo `num2`. The result is always non-negative, the sign of `num2` is ignored.

# Parameters

`num1`  

`num2`  
The modulo that is being evaluated.

# Return Values

# Errors/Exceptions

Throws a DivisionByZeroError if `num2` is `0`.

Prior to PHP 8.0.0, an `E_WARNING` was raised instead.

# Examples

<div class="example">

<div class="title">

`gmp_mod` example

</div>

```
<?php
$mod = gmp_mod("8", "3");
echo gmp_strval($mod) . "\n";
?>

    
```

    2

        

</div>

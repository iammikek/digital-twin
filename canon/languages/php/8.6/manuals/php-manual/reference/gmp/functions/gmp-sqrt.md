<!-- Source: PHP Documentation, php/doc-en, reference/gmp/functions/gmp-sqrt.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gmp_sqrt

Calculate square root

# Description

    GMP gmp_sqrt(GMP $num)

Calculates square root of `num`.

# Parameters

`num`  

# Return Values

The integer portion of the square root, as a GMP number.

# Errors/Exceptions

Throws a ValueError if `num` is negative.

Prior to PHP 8.0.0, an `E_WARNING` was raised instead.

# Examples

<div class="example">

<div class="title">

`gmp_sqrt` example

</div>

```
<?php
$sqrt1 = gmp_sqrt("9");
$sqrt2 = gmp_sqrt("7");
$sqrt3 = gmp_sqrt("1524157875019052100");

echo gmp_strval($sqrt1) . "\n";
echo gmp_strval($sqrt2) . "\n";
echo gmp_strval($sqrt3) . "\n";
?>

    
```

    3
    2
    1234567890

        

</div>

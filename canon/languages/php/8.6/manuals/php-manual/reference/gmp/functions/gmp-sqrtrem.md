<!-- Source: PHP Documentation, php/doc-en, reference/gmp/functions/gmp-sqrtrem.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gmp_sqrtrem

Square root with remainder

# Description

    array gmp_sqrtrem(GMP $num)

Calculate the square root of a number, with remainder.

# Parameters

`num`  
The number being square rooted.

# Return Values

Returns array where first element is the integer square root of `num` and the second is the remainder (i.e., the difference between `num` and the first element squared).

# Errors/Exceptions

Throws a ValueError if `num` is negative.

Prior to PHP 8.0.0, an `E_WARNING` was raised instead.

# Examples

<div class="example">

<div class="title">

`gmp_sqrtrem` example

</div>

```
<?php
list($sqrt1, $sqrt1rem) = gmp_sqrtrem("9");
list($sqrt2, $sqrt2rem) = gmp_sqrtrem("7");
list($sqrt3, $sqrt3rem) = gmp_sqrtrem("1048576");

echo gmp_strval($sqrt1) . ", " . gmp_strval($sqrt1rem) . "\n";
echo gmp_strval($sqrt2) . ", " . gmp_strval($sqrt2rem) . "\n";
echo gmp_strval($sqrt3) . ", " . gmp_strval($sqrt3rem) . "\n";
?>

    
```

    3, 0
    2, 3
    1024, 0

        

</div>

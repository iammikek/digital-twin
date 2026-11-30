<!-- Source: PHP Documentation, php/doc-en, reference/gmp/functions/gmp-sign.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gmp_sign

Sign of number

# Description

    int gmp_sign(GMP $num)

Checks the sign of a number.

# Parameters

`num`  
Either a `GMP` object, or a numeric string provided that it is possible to convert the latter to an `int`.

# Return Values

Returns 1 if `num` is positive, -1 if `num` is negative, and 0 if `num` is zero.

# Examples

<div class="example">

<div class="title">

`gmp_sign` example

</div>

```
<?php
// positive
echo gmp_sign("500") . "\n";

// negative
echo gmp_sign("-500") . "\n";

// zero
echo gmp_sign("0") . "\n";
?>

    
```

    1
    -1
    0

        

</div>

# See Also

`gmp_abs`, `abs`

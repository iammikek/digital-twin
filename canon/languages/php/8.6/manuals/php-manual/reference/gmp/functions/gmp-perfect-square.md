<!-- Source: PHP Documentation, php/doc-en, reference/gmp/functions/gmp-perfect-square.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gmp_perfect_square

Perfect square check

# Description

    bool gmp_perfect_square(GMP $num)

Check if a number is a perfect square.

# Parameters

`num`  
The number being checked as a perfect square.

# Return Values

Returns `true` if `num` is a perfect square, `false` otherwise.

# Examples

<div class="example">

<div class="title">

`gmp_perfect_square` example

</div>

```
<?php
// 3 * 3, perfect square
var_dump(gmp_perfect_square("9"));

// not a perfect square
var_dump(gmp_perfect_square("7"));

// 1234567890 * 1234567890, perfect square
var_dump(gmp_perfect_square("1524157875019052100"));
?>

    
```

    bool(true)
    bool(false)
    bool(true)

        

</div>

# See Also

`gmp_perfect_power`, `gmp_sqrt`, `gmp_sqrtrem`

<!-- Source: PHP Documentation, php/doc-en, reference/gmp/functions/gmp-hamdist.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gmp_hamdist

Hamming distance

# Description

    int gmp_hamdist(GMP $num1, GMP $num2)

Returns the hamming distance between `num1` and `num2`. Both operands should be non-negative.

# Parameters

`num1`  
It should be positive.

`num2`  
It should be positive.

# Return Values

The hamming distance between `num1` and `num2`, as an `int`.

If one operand is negative and the other is not, `-1` is returned.

# Examples

<div class="example">

<div class="title">

`gmp_hamdist` example

</div>

```
<?php
$ham1 = gmp_init("1001010011", 2);
$ham2 = gmp_init("1011111100", 2);
echo gmp_hamdist($ham1, $ham2) . "\n";

/* hamdist is equivalent to: */
echo gmp_popcount(gmp_xor($ham1, $ham2)) . "\n";
?>

    
```

    6
    6

        

</div>

# See Also

`gmp_popcount`, `gmp_xor`

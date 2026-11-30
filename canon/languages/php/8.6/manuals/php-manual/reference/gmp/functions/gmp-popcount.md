<!-- Source: PHP Documentation, php/doc-en, reference/gmp/functions/gmp-popcount.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gmp_popcount

Population count

# Description

    int gmp_popcount(GMP $num)

Get the population count.

# Parameters

`num`  

# Return Values

The population count of `num`, as an `int`.

If `num` is negative, `-1` is returned.

# Examples

<div class="example">

<div class="title">

`gmp_popcount` example

</div>

```
<?php
$pop1 = gmp_init("10000101", 2); // 3 1's
echo gmp_popcount($pop1) . "\n";
$pop2 = gmp_init("11111110", 2); // 7 1's
echo gmp_popcount($pop2) . "\n";
?>

    
```

    3
    7

        

</div>

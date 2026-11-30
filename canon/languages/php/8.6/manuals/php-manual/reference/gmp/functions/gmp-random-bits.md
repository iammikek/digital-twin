<!-- Source: PHP Documentation, php/doc-en, reference/gmp/functions/gmp-random-bits.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gmp_random_bits

Random number

# Description

    GMP gmp_random_bits(int $bits)

Generate a random number. The number will be between `0` and `2$bits - 1`.

`bits` must be greater than 0, and the maximum value is restricted by available memory.

# Parameters

`bits`  
The number of bits to generate.

# Return Values

A random GMP number.

# Errors/Exceptions

If `bits` is less than `1`, a ValueError will be thrown.

# Examples

<div class="example">

<div class="title">

`gmp_random_bits` example

</div>

```
<?php
$rand1 = gmp_random_bits(3); // random number from 0 to 7
$rand2 = gmp_random_bits(5); // random number from 0 to 31

echo gmp_strval($rand1) . "\n";
echo gmp_strval($rand2) . "\n";
?>

    
```

    3
    15

        

</div>

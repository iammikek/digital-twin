<!-- Source: PHP Documentation, php/doc-en, reference/gmp/functions/gmp-random-range.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gmp_random_range

Get a uniformly selected integer

# Description

    GMP gmp_random_range(GMP $min, GMP $max)

Generate a random number. The number will be between `min` and `max`.

`min` and `max` can both be negative, but `min` must always be less than `max`.

# Parameters

`min`  
A GMP number representing the lower bound for the random number

`max`  
A GMP number representing the upper bound for the random number

# Return Values

Returns a `GMP` object which contains a uniformly selected integer from the closed interval \[`min`, `max`\]. Both `min` and `max` are possible return values.

# Errors/Exceptions

If `max` is less than `min`, a ValueError will be thrown.

# Examples

<div class="example">

<div class="title">

`gmp_random_range` example

</div>

```
     
<?php
$rand1 = gmp_random_range(0, 100);    // random number between 0 and 100
$rand2 = gmp_random_range(-100, -10); // random number between -100 and -10

echo gmp_strval($rand1) . "\n";
echo gmp_strval($rand2) . "\n";
?>

    
```

    42
    -67

        

</div>

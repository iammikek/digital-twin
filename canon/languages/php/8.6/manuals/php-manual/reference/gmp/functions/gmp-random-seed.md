<!-- Source: PHP Documentation, php/doc-en, reference/gmp/functions/gmp-random-seed.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gmp_random_seed

Sets the RNG seed

# Description

    void gmp_random_seed(GMP $seed)

# Parameters

`seed`  
The seed to be set for the `gmp_random_bits` and `gmp_random_range` functions.

# Return Values

# Errors/Exceptions

Throws a `ValueError` if `seed` is invalid.

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | If `seed` is invalid, `gmp_random_seed` now throws a `ValueError`. Previously it emitted an `E_WARNING` and returned `false`. |

# Examples

<div class="example">

<div class="title">

`gmp_random_seed` example

</div>

```
<?php
// set the seed
gmp_random_seed(100);

var_dump(gmp_strval(gmp_random_bits(10)));

// set the seed to something else
gmp_random_seed(gmp_init(-100));

var_dump(gmp_strval(gmp_random_range(0, 100)));

// set the seed to something invalid
try {
    gmp_random_seed('not a number');
} catch (\ValueError $e) {
    echo $e->getMessage(), PHP_EOL;
}

    
```

    string(3) "800"
    string(2) "32"
    gmp_random_seed(): Argument #1 ($seed) is not an integer string

        

</div>

# See Also

gmp_init

gmp_random_bits

gmp_random_range

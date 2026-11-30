<!-- Source: PHP Documentation, php/doc-en, reference/random/functions/mt-rand.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mt_rand

Generate a random value via the Mersenne Twister Random Number Generator

# Description

    int mt_rand()

    int mt_rand(int $min, int $max)

Many random number generators of older libcs have dubious or unknown characteristics and are slow. The `mt_rand` function is a drop-in replacement for the older `rand`. It uses a random number generator with known characteristics using the [Mersenne Twister](https://www.math.sci.hiroshima-u.ac.jp/~m-mat/MT/emt.html), which will produce random numbers four times faster than what the average libc rand() provides.

If called without the optional `min`, `max` arguments `mt_rand` returns a pseudo-random value between 0 and `mt_getrandmax`. If you want a random number between 5 and 15 (inclusive), for example, use `mt_rand(5, 15)`.

# Parameters

`min`  
Optional lowest value to be returned (default: 0)

`max`  
Optional highest value to be returned (default: `mt_getrandmax`)

# Return Values

A random integer value between `min` (or 0) and `max` (or `mt_getrandmax`, inclusive).

# Errors/Exceptions

- If `max` is less than `min`, a `ValueError` will be thrown.

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | A `ValueError` will be thrown if `max` is less than `min`; previously an `E_WARNING` was raised, and the function returned `false`. |
| 7.2.0 | `mt_rand` [has received a bug fix](#migration72.incompatible.rand-mt_rand-output) for a modulo bias bug. This means that sequences generated with a specific seed may differ from PHP 7.1 on 64-bit machines. |
| 7.1.0 | `rand` [has been made](#migration71.incompatible.rand-srand-aliases) an alias of `mt_rand`. |
| 7.1.0 | `mt_rand` [has been updated](#migration71.incompatible.fixes-to-mt_rand-algorithm) to use the fixed, correct, version of the Mersenne Twister algorithm. To fall back to the old behaviour, use `mt_srand` with `MT_RAND_PHP` as the second parameter. |

# Examples

<div class="example">

<div class="title">

`mt_rand` example

</div>

```
<?php
echo mt_rand(), "\n";
echo mt_rand(), "\n";

echo mt_rand(5, 15), "\n";
?>

    
```

    1604716014
    1478613278
    6

        

</div>

# Notes

> [!WARNING]
> `min` `max` range must be within the range `mt_getrandmax`. i.e. (`max` - `min`) \<= `mt_getrandmax` Otherwise, `mt_rand` may return poorer random numbers than it should.

# See Also

`mt_srand`, `mt_getrandmax`, `random_int`, `random_bytes`

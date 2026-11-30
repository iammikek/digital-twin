<!-- Source: PHP Documentation, php/doc-en, reference/random/functions/rand.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

rand

Generate a random integer

# Description

    int rand()

    int rand(int $min, int $max)

If called without the optional `min`, `max` arguments `rand` returns a pseudo-random integer between 0 and `getrandmax`. If you want a random number between 5 and 15 (inclusive), for example, use `rand(5, 15)`.

> [!NOTE]
> Prior to PHP 7.1.0, `getrandmax` was only 32767 on some platforms (such as Windows). If you require a range larger than 32767, specifying `min` and `max` will allow you to create a range larger than this, or consider using `mt_rand` instead.

> [!NOTE]
> As of PHP 7.1.0, `rand` uses the same random number generator as `mt_rand`. To preserve backwards compatibility `rand` allows `max` to be smaller than `min` as opposed to returning `false` as `mt_rand`.

# Parameters

`min`  
The lowest value to return (default: 0)

`max`  
The highest value to return (default: `getrandmax`)

# Return Values

A pseudo random value between `min` (or 0) and `max` (or `getrandmax`, inclusive).

# Changelog

| Version | Description |
|----|----|
| 7.2.0 | `rand` [has received a bug fix](#migration72.incompatible.rand-mt_rand-output) for a modulo bias bug. This means that sequences generated with a specific seed may differ from PHP 7.1 on 64-bit machines. |
| 7.1.0 | `rand` [has been made](#migration71.incompatible.rand-srand-aliases) an alias of `mt_rand`. |

# Examples

<div class="example">

<div class="title">

`rand` example

</div>

```
<?php
echo rand(), "\n";
echo rand(), "\n";

echo rand(5, 15), "\n";
?>

    
```

    7771
    22264
    11

        

</div>

# Notes

> [!WARNING]
> `min` `max` range must be within the range `getrandmax`. i.e. abs(`max` - `min`) \<= `getrandmax`. Otherwise, `rand` may return poor-quality random numbers.

# See Also

`srand`, `getrandmax`, `mt_rand`, `random_int`, `random_bytes`

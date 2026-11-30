<!-- Source: PHP Documentation, php/doc-en, reference/array/functions/shuffle.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

shuffle

Shuffle an array

# Description

    true shuffle(array $array)

This function shuffles (randomizes the order of the elements in) an array.

# Parameters

`array`  
The array.

# Return Values

# Changelog

| Version | Description |
|----|----|
| 7.1.0 | The internal randomization algorithm [has been changed](#migration71.incompatible.rand-srand-aliases) to use the [Mersenne Twister](https://www.math.sci.hiroshima-u.ac.jp/~m-mat/MT/emt.html) Random Number Generator instead of the libc rand function. |

# Examples

<div class="example">

<div class="title">

`shuffle` example

</div>

```
<?php
$numbers = range(1, 20);
shuffle($numbers);
foreach ($numbers as $number) {
    echo "$number ";
}
?>

    
```

</div>

# Notes

# See Also

`Random\Randomizer::shuffleArray`, `Random\Randomizer::shuffleBytes`, `Random\Randomizer::pickArrayKeys`,

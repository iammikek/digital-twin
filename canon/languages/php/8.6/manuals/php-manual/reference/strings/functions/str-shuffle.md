<!-- Source: PHP Documentation, php/doc-en, reference/strings/functions/str-shuffle.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

str_shuffle

Randomly shuffles a string

# Description

    string str_shuffle(string $string)

`str_shuffle` shuffles a string. One permutation of all possible is created.

# Parameters

`string`  
The input string.

# Return Values

Returns the shuffled string.

# Changelog

| Version | Description |
|----|----|
| 7.1.0 | The internal randomization algorithm [has been changed](#migration71.incompatible.rand-srand-aliases) to use the [Mersenne Twister](https://www.math.sci.hiroshima-u.ac.jp/~m-mat/MT/emt.html) Random Number Generator instead of the libc rand function. |

# Examples

<div class="example">

<div class="title">

`str_shuffle` example

</div>

```
<?php
$str = 'abcdef';
$shuffled = str_shuffle($str);

// This will echo something like: bfdaec
echo $shuffled;
?>

    
```

</div>

# See Also

`Random\Randomizer::shuffleBytes`, `Random\Randomizer::shuffleArray`

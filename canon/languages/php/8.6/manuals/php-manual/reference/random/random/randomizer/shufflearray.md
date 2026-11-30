<!-- Source: PHP Documentation, php/doc-en, reference/random/random/randomizer/shufflearray.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Random\Randomizer::shuffleArray

Get a permutation of an array

# Description

    array Random\Randomizer::shuffleArray(array $array)

Returns a uniformly selected permutation of the input `array`.

Each possible permutation of the input `array` is equally likely to be returned.

# Parameters

`array`  
The `array` whose values are shuffled.

The input `array` will not be modified.

# Return Values

A permutation of the values of `array`.

Array keys of the input `array` will not be preserved; the returned `array` will be a list (`array_is_list`).

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

`Random\Randomizer::shuffleArray` example

</div>

```
<?php
$r = new \Random\Randomizer();

$fruits = [ 'red' => '🍎', 'green' => '🥝', 'yellow' => '🍌', 'pink' => '🍑', 'purple' => '🍇' ];

// Shuffle array:
echo "Salad: ", implode(', ', $r->shuffleArray($fruits)), "\n";

// Shuffle again:
echo "Another Salad: ", implode(', ', $r->shuffleArray($fruits)), "\n";
?>

   
```

    Salad: 🍎, 🥝, 🍇, 🍌, 🍑
    Another Salad: 🍑, 🍇, 🥝, 🍎, 🍌

       

</div>

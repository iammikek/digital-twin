<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/map/xor.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Map::xor

Creates a new map using keys of either the current instance or of another map, but not of both

# Description

    Ds\Map Ds\Map::xor(Ds\Map $map)

Creates a new map containing keys of the current instance as well as another `map`, but not of both.

`A ⊖ B = {x : x ∈ (A \ B) ∪ (B \ A)}`

# Parameters

`map`  
The other map.

# Return Values

A new map containing keys in the current instance as well as another `map`, but not in both.

# See Also

[Symmetric Difference](https://en.wikipedia.org/wiki/Symmetric_difference) on Wikipedia

# Examples

<div class="example">

<div class="title">

`Ds\Map::xor` example

</div>

```
<?php
$a = new \Ds\Map(["a" => 1, "b" => 2, "c" => 3]);
$b = new \Ds\Map(["b" => 4, "c" => 5, "d" => 6]);

print_r($a->xor($b));
?>

   
```

    Ds\Map Object
    (
        [0] => Ds\Pair Object
            (
                [key] => a
                [value] => 1
            )

        [1] => Ds\Pair Object
            (
                [key] => d
                [value] => 6
            )

    )

       

</div>

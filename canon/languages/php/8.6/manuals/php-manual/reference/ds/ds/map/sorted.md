<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/map/sorted.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Map::sorted

Returns a copy, sorted by value

# Description

    Ds\Map Ds\Map::sorted([callable $comparator])

Returns a copy, sorted by value using an optional `comparator` function.

# Parameters

`comparator`  

# Return Values

Returns a copy of the map, sorted by value.

# Examples

<div class="example">

<div class="title">

`Ds\Map::sort` example

</div>

```
<?php
$map = new \Ds\Map(["a" => 2, "b" => 3, "c" => 1]);

print_r($map->sorted());
?>

   
```

    Ds\Map Object
    (
        [0] => Ds\Pair Object
            (
                [key] => c
                [value] => 1
            )

        [1] => Ds\Pair Object
            (
                [key] => a
                [value] => 2
            )

        [2] => Ds\Pair Object
            (
                [key] => b
                [value] => 3
            )

    )

       

</div>

<div class="example">

<div class="title">

`Ds\Map::sort` example using a comparator

</div>

```
<?php
$map = new \Ds\Map(["a" => 2, "b" => 3, "c" => 1]);

// Reverse
$sorted = $map->sorted(function($a, $b) {
    return $b <=> $a;
});

print_r($sorted);
?>

   
```

    Ds\Map Object
    (
        [0] => Ds\Pair Object
            (
                [key] => b
                [value] => 3
            )

        [1] => Ds\Pair Object
            (
                [key] => a
                [value] => 2
            )

        [2] => Ds\Pair Object
            (
                [key] => c
                [value] => 1
            )

    )

       

</div>

<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/map/ksorted.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Map::ksorted

Returns a copy, sorted by key

# Description

    Ds\Map Ds\Map::ksorted([callable $comparator])

Returns a copy sorted by key, using an optional `comparator` function.

# Parameters

`comparator`  

# Return Values

Returns a copy of the map, sorted by key.

# Examples

<div class="example">

<div class="title">

`Ds\Map::ksorted` example

</div>

```
<?php
$map = new \Ds\Map(["b" => 2, "c" => 3, "a" => 1]);

print_r($map->ksorted());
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
                [key] => b
                [value] => 2
            )

        [2] => Ds\Pair Object
            (
                [key] => c
                [value] => 3
            )

    )

       

</div>

<div class="example">

<div class="title">

`Ds\Map::ksorted` example using a comparator

</div>

```
<?php
$map = new \Ds\Map([1 => "x", 2 => "y", 0 => "z"]);

// Reverse
$sorted = $map->ksorted(function($a, $b) {
    return $b <=> $a;
});

print_r($sorted);
?>

   
```

    Ds\Map Object
    (
        [0] => Ds\Pair Object
            (
                [key] => 2
                [value] => y
            )

        [1] => Ds\Pair Object
            (
                [key] => 1
                [value] => x
            )

        [2] => Ds\Pair Object
            (
                [key] => 0
                [value] => z
            )

    )

       

</div>

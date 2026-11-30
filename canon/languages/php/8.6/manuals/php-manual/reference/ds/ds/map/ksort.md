<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/map/ksort.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Map::ksort

Sorts the map in-place by key

# Description

    void Ds\Map::ksort([callable $comparator])

Sorts the map in-place by key, using an optional `comparator` function.

# Parameters

`comparator`  

# Return Values

# Examples

<div class="example">

<div class="title">

`Ds\Map::ksort` example

</div>

```
<?php
$map = new \Ds\Map(["b" => 2, "c" => 3, "a" => 1]);
$map->ksort();

print_r($map);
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

`Ds\Map::ksort` example using a comparator

</div>

```
<?php
$map = new \Ds\Map([1 => "x", 2 => "y", 0 => "z"]);

// Reverse
$map->ksort(function($a, $b) {
    return $b <=> $a;
});

print_r($map);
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

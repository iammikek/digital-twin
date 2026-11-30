<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/map/sort.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Map::sort

Sorts the map in-place by value

# Description

    void Ds\Map::sort([callable $comparator])

Sorts the map in-place by value, using an optional `comparator` function.

# Parameters

`comparator`  

# Return Values

# Examples

<div class="example">

<div class="title">

`Ds\Map::sort` example

</div>

```
<?php
$map = new \Ds\Map(["a" => 2, "b" => 3, "c" => 1]);
$map->sort();

print_r($map);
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

$map->sort(function($a, $b) {
    return $b <=> $a;
});

print_r($map);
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

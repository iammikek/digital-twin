<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/map/copy.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Map::copy

Returns a shallow copy of the map

# Description

    Ds\Map Ds\Map::copy()

Returns a shallow copy of the map.

# Parameters

# Return Values

Returns a shallow copy of the map.

# Examples

<div class="example">

<div class="title">

`Ds\Map::copy` example

</div>

```
<?php
$map = new \Ds\Map([
    "a" => 1,
    "b" => 2,
    "c" => 3,
]);

print_r($map->copy());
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

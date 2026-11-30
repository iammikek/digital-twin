<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/map/reversed.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Map::reversed

Returns a reversed copy

# Description

    Ds\Map Ds\Map::reversed()

Returns a reversed copy of the map.

# Parameters

# Return Values

A reversed copy of the map.

> [!NOTE]
> The current instance is not affected.

# Examples

<div class="example">

<div class="title">

`Ds\Map::reversed` example

</div>

```
<?php
$map = new \Ds\Map(["a" => 1, "b" => 2, "c" => 3]);

print_r($map->reversed());
?>

   
```

    Ds\Map Object
    (
        [0] => Ds\Pair Object
            (
                [key] => c
                [value] => 3
            )

        [1] => Ds\Pair Object
            (
                [key] => b
                [value] => 2
            )

        [2] => Ds\Pair Object
            (
                [key] => a
                [value] => 1
            )

    )

       

</div>

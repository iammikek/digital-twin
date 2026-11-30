<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/map/reverse.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Map::reverse

Reverses the map in-place

# Description

    void Ds\Map::reverse()

Reverses the map in-place.

# Parameters

# Return Values

# Examples

<div class="example">

<div class="title">

`Ds\Map::reverse` example

</div>

```
<?php
$map = new \Ds\Map(["a" => 1, "b" => 2, "c" => 3]);
$map->reverse();

print_r($map);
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

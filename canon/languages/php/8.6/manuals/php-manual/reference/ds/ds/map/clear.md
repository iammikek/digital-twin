<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/map/clear.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Map::clear

Removes all values

# Description

    void Ds\Map::clear()

Removes all values from the map.

# Parameters

# Return Values

# Examples

<div class="example">

<div class="title">

`Ds\Map::clear` example

</div>

```
<?php
$map = new \Ds\Map([
    "a" => 1,
    "b" => 2,
    "c" => 3,
]);
print_r($map);

$map->clear();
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
    Ds\Map Object
    (
    )

       

</div>

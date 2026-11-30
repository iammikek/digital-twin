<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/map/apply.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Map::apply

Updates all values by applying a callback function to each value

# Description

    void Ds\Map::apply(callable $callback)

Updates all values by applying a `callback` function to each value in the map.

# Parameters

`callback`  
    mixed callback(mixed $key, mixed $value)

A `callable` to apply to each value in the map.

The callback should return what the value should be replaced by.

# Return Values

# Examples

<div class="example">

<div class="title">

`Ds\Map::apply` example

</div>

```
<?php
$map = new \Ds\Map(["a" => 1, "b" => 2, "c" => 3]);
$map->apply(function($key, $value) { return $value * 2; });

print_r($map);
?>

   
```

    Ds\Map Object
    (
        [0] => Ds\Pair Object
            (
                [key] => a
                [value] => 2
            )

        [1] => Ds\Pair Object
            (
                [key] => b
                [value] => 4
            )

        [2] => Ds\Pair Object
            (
                [key] => c
                [value] => 6
            )

    )

       

</div>

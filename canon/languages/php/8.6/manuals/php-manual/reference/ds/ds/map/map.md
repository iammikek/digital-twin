<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/map/map.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Map::map

Returns the result of applying a callback to each value

# Description

    Ds\Map Ds\Map::map(callable $callback)

Returns the result of applying a `callback` function to each value of the map.

# Parameters

`callback`  
    mixed callback(mixed $key, mixed $value)

A `callable` to apply to each value in the map.

The callable should return what the key will be mapped to in the resulting map.

# Return Values

The result of applying a `callback` to each value in the map.

> [!NOTE]
> The keys and values of the current instance won't be affected.

# Examples

<div class="example">

<div class="title">

`Ds\Map::map` example

</div>

```
<?php
$map = new \Ds\Map(["a" => 1, "b" => 2, "c" => 3]);

print_r($map->map(function($key, $value) { return $value * 2; }));
print_r($map);
?>

   
```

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

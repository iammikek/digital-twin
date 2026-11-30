<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/map/merge.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Map::merge

Returns the result of adding all given associations

# Description

    Ds\Map Ds\Map::merge(mixed $values)

Returns the result of associating all keys of a given `traversable` object or `array` with their corresponding values, combined with the current instance.

> [!NOTE]
> Values of the current instance will be overwritten by those provided where keys are equal.

# Parameters

`values`  
A `traversable` object or an `array`.

# Return Values

The result of associating all keys of a given `traversable` object or `array` with their corresponding values, combined with the current instance.

> [!NOTE]
> The current instance won't be affected.

# Examples

<div class="example">

<div class="title">

`Ds\Map::merge` example

</div>

```
<?php
$map = new \Ds\Map(["a" => 1, "b" => 2, "c" => 3]);

print_r($map->merge(["a" => 10, "e" => 50]));
?>

   
```

    Ds\Map Object
    (
        [0] => Ds\Pair Object
            (
                [key] => a
                [value] => 10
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

        [3] => Ds\Pair Object
            (
                [key] => e
                [value] => 50
            )

    )

       

</div>

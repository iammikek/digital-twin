<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/map/putAll.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Map::putAll

Associates all key-value pairs of a traversable object or array

# Description

    void Ds\Map::putAll(mixed $pairs)

Associates all key-value `pairs` of a `traversable` object or `array`.

> [!NOTE]
> Keys of type `object` are supported. If an object implements `Ds\Hashable`, equality will be determined by the object's `equals` function. If an object does not implement `Ds\Hashable`, objects must be references to the same instance to be considered equal.

# Parameters

`pairs`  
`traversable` object or `array`.

# Return Values

# Examples

<div class="example">

<div class="title">

`Ds\Map::putAll` example

</div>

```
<?php
$map = new \Ds\Map();

$map->putAll([
    "a" => 1,
    "b" => 2,
    "c" => 3,
]);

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

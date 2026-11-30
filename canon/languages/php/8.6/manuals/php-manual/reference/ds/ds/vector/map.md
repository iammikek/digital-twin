<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/vector/map.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Vector::map

Returns the result of applying a callback to each value

# Description

    Ds\Vector Ds\Vector::map(callable $callback)

Returns the result of applying a `callback` function to each value in the vector.

# Parameters

`callback`  
    mixed callback(mixed $value)

A `callable` to apply to each value in the vector.

The callable should return what the new value will be in the new vector.

# Return Values

The result of applying a `callback` to each value in the vector.

> [!NOTE]
> The values of the current instance won't be affected.

# Examples

<div class="example">

<div class="title">

`Ds\Vector::map` example

</div>

```
<?php
$vector = new \Ds\Vector([1, 2, 3]);

print_r($vector->map(function($value) { return $value * 2; }));
print_r($vector);
?>

   
```

    Ds\Vector Object
    (
        [0] => 2
        [1] => 4
        [2] => 6
    )
    Ds\Vector Object
    (
        [0] => 1
        [1] => 2
        [2] => 3
    )

       

</div>

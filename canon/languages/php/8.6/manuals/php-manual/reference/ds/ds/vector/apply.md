<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/vector/apply.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Vector::apply

Updates all values by applying a callback function to each value

# Description

    void Ds\Vector::apply(callable $callback)

Updates all values by applying a `callback` function to each value in the vector.

# Parameters

`callback`  
    mixed callback(mixed $value)

A `callable` to apply to each value in the vector.

The callback should return what the value should be replaced by.

# Return Values

# Examples

<div class="example">

<div class="title">

`Ds\Vector::apply` example

</div>

```
<?php
$vector = new \Ds\Vector([1, 2, 3]);
$vector->apply(function($value) { return $value * 2; });

print_r($vector);
?>

   
```

    Ds\Vector Object
    (
        [0] => 2
        [1] => 4
        [2] => 6
    )

       

</div>

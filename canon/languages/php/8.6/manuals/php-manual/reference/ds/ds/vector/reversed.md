<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/vector/reversed.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Vector::reversed

Returns a reversed copy

# Description

    Ds\Vector Ds\Vector::reversed()

Returns a reversed copy of the vector.

# Parameters

# Return Values

A reversed copy of the vector.

> [!NOTE]
> The current instance is not affected.

# Examples

<div class="example">

<div class="title">

`Ds\Vector::reversed` example

</div>

```
<?php
$vector = new \Ds\Vector(["a", "b", "c"]);

print_r($vector->reversed());
print_r($vector);
?>

   
```

    Ds\Vector Object
    (
        [0] => c
        [1] => b
        [2] => a
    )
    Ds\Vector Object
    (
        [0] => a
        [1] => b
        [2] => c
    )

       

</div>

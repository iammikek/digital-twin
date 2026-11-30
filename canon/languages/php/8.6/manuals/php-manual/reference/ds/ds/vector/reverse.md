<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/vector/reverse.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Vector::reverse

Reverses the vector in-place

# Description

    void Ds\Vector::reverse()

Reverses the vector in-place.

# Parameters

# Return Values

# Examples

<div class="example">

<div class="title">

`Ds\Vector::reverse` example

</div>

```
<?php
$vector = new \Ds\Vector(["a", "b", "c"]);
$vector->reverse();

print_r($vector);
?>

   
```

    Ds\Vector Object
    (
        [0] => c
        [1] => b
        [2] => a
    )

       

</div>

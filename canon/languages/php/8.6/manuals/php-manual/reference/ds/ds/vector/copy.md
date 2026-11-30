<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/vector/copy.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Vector::copy

Returns a shallow copy of the vector

# Description

    Ds\Vector Ds\Vector::copy()

Returns a shallow copy of the vector.

# Parameters

# Return Values

Returns a shallow copy of the vector.

# Examples

<div class="example">

<div class="title">

`Ds\Vector::copy` example

</div>

```
<?php
$a = new \Ds\Vector([1, 2, 3]);
$b = $a->copy();

// Updating the copy doesn't affect the original
$b->push(4);

print_r($a);
print_r($b);
?>

   
```

    Ds\Vector Object
    (
        [0] => 1
        [1] => 2
        [2] => 3
    )
    Ds\Vector Object
    (
        [0] => 1
        [1] => 2
        [2] => 3
        [3] => 4
    )

       

</div>

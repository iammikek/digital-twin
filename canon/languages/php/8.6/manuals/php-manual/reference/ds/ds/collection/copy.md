<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/collection/copy.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Collection::copy

Returns a shallow copy of the collection

# Description

    Ds\Collection Ds\Collection::copy()

Returns a shallow copy of the collection.

# Parameters

# Return Values

Returns a shallow copy of the collection.

# Examples

<div class="example">

<div class="title">

`Ds\Collection::copy` example

</div>

```
<?php
$a = new \Ds\Vector([1, 2, 3]);
$b = $a->copy();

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

<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/vector/sorted.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Vector::sorted

Returns a sorted copy

# Description

    Ds\Vector Ds\Vector::sorted([callable $comparator])

Returns a sorted copy, using an optional `comparator` function.

# Parameters

`comparator`  

# Return Values

Returns a sorted copy of the vector.

# Examples

<div class="example">

<div class="title">

`Ds\Vector::sorted` example

</div>

```
<?php
$vector = new \Ds\Vector([4, 5, 1, 3, 2]);

print_r($vector->sorted());
?>

   
```

    Ds\Vector Object
    (
        [0] => 1
        [1] => 2
        [2] => 3
        [3] => 4
        [4] => 5
    )

       

</div>

<div class="example">

<div class="title">

`Ds\Vector::sorted` example using a comparator

</div>

```
<?php
$vector = new \Ds\Vector([4, 5, 1, 3, 2]);

$sorted = $vector->sorted(function($a, $b) {
    return $b <=> $a;
});

print_r($sorted);
?>

   
```

    Ds\Vector Object
    (
        [0] => 5
        [1] => 4
        [2] => 3
        [3] => 2
        [4] => 1
    )

       

</div>

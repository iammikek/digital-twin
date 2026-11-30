<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/vector/sort.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Vector::sort

Sorts the vector in-place

# Description

    void Ds\Vector::sort([callable $comparator])

Sorts the vector in-place, using an optional `comparator` function.

# Parameters

`comparator`  

# Return Values

# Examples

<div class="example">

<div class="title">

`Ds\Vector::sort` example

</div>

```
<?php
$vector = new \Ds\Vector([4, 5, 1, 3, 2]);
$vector->sort();

print_r($vector);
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

`Ds\Vector::sort` example using a comparator

</div>

```
<?php
$vector = new \Ds\Vector([4, 5, 1, 3, 2]);

$vector->sort(function($a, $b) {
    return $b <=> $a;
});

print_r($vector);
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

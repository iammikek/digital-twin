<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/set/sort.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Set::sort

Sorts the set in-place

# Description

    void Ds\Set::sort([callable $comparator])

Sorts the set in-place, using an optional `comparator` function.

# Parameters

`comparator`  

# Return Values

# Examples

<div class="example">

<div class="title">

`Ds\Set::sort` example

</div>

```
<?php
$set = new \Ds\Set([4, 5, 1, 3, 2]);
$set->sort();

print_r($set);
?>

   
```

    Ds\Set Object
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

`Ds\Set::sort` example using a comparator

</div>

```
<?php
$set = new \Ds\Set([4, 5, 1, 3, 2]);

$set->sort(function($a, $b) {
    return $b <=> $a;
});

print_r($set);
?>

   
```

    Ds\Set Object
    (
        [0] => 5
        [1] => 4
        [2] => 3
        [3] => 2
        [4] => 1
    )

       

</div>

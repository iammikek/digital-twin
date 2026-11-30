<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/set/sorted.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Set::sorted

Returns a sorted copy

# Description

    Ds\Set Ds\Set::sorted([callable $comparator])

Returns a sorted copy, using an optional `comparator` function.

# Parameters

`comparator`  

# Return Values

Returns a sorted copy of the set.

# Examples

<div class="example">

<div class="title">

`Ds\Set::sorted` example

</div>

```
<?php
$set = new \Ds\Set([4, 5, 1, 3, 2]);

print_r($set->sorted());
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

`Ds\Set::sorted` example using a comparator

</div>

```
<?php
$set = new \Ds\Set([4, 5, 1, 3, 2]);

$sorted = $set->sorted(function($a, $b) {
    return $b <=> $a;
});

print_r($sorted);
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

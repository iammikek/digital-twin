<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/sequence/sorted.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Sequence::sorted

Returns a sorted copy

# Description

    Ds\Sequence Ds\Sequence::sorted([callable $comparator])

Returns a sorted copy, using an optional `comparator` function.

# Parameters

`comparator`  

# Return Values

Returns a sorted copy of the sequence.

# Examples

<div class="example">

<div class="title">

`Ds\Sequence::sorted` example

</div>

```
<?php
$sequence = new \Ds\Vector([4, 5, 1, 3, 2]);

print_r($sequence->sorted());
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

`Ds\Sequence::sorted` example using a comparator

</div>

```
<?php
$sequence = new \Ds\Vector([4, 5, 1, 3, 2]);

$sorted = $sequence->sorted(function($a, $b) {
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

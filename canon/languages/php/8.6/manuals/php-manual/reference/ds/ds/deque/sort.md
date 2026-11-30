<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/deque/sort.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Deque::sort

Sorts the deque in-place

# Description

    void Ds\Deque::sort([callable $comparator])

Sorts the deque in-place, using an optional `comparator` function.

# Parameters

`comparator`  

# Return Values

# Examples

<div class="example">

<div class="title">

`Ds\Deque::sort` example

</div>

```
<?php
$deque = new \Ds\Deque([4, 5, 1, 3, 2]);
$deque->sort();

print_r($deque);
?>

   
```

    Ds\Deque Object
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

`Ds\Deque::sort` example using a comparator

</div>

```
<?php
$deque = new \Ds\Deque([4, 5, 1, 3, 2]);

$deque->sort(function($a, $b) {
    return $b <=> $a;
});

print_r($deque);
?>

   
```

    Ds\Deque Object
    (
        [0] => 5
        [1] => 4
        [2] => 3
        [3] => 2
        [4] => 1
    )

       

</div>

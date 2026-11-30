<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/deque/sorted.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Deque::sorted

Returns a sorted copy

# Description

    Ds\Deque Ds\Deque::sorted([callable $comparator])

Returns a sorted copy, using an optional `comparator` function.

# Parameters

`comparator`  

# Return Values

Returns a sorted copy of the deque.

# Examples

<div class="example">

<div class="title">

`Ds\Deque::sorted` example

</div>

```
<?php
$deque = new \Ds\Deque([4, 5, 1, 3, 2]);

print_r($deque->sorted());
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

`Ds\Deque::sorted` example using a comparator

</div>

```
<?php
$deque = new \Ds\Deque([4, 5, 1, 3, 2]);

$sorted = $deque->sorted(function($a, $b) {
    return $b <=> $a;
});

print_r($sorted);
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

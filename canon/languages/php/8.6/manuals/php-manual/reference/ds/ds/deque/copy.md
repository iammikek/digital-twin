<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/deque/copy.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Deque::copy

Returns a shallow copy of the deque

# Description

    Ds\Deque Ds\Deque::copy()

Returns a shallow copy of the deque.

# Parameters

# Return Values

A shallow copy of the deque.

# Examples

<div class="example">

<div class="title">

`Ds\Deque::copy` example

</div>

```
<?php
$a = new \Ds\Deque([1, 2, 3]);
$b = $a->copy();

$b->push(4);

print_r($a);
print_r($b);
?>

   
```

    Ds\Deque Object
    (
        [0] => 1
        [1] => 2
        [2] => 3
    )
    Ds\Deque Object
    (
        [0] => 1
        [1] => 2
        [2] => 3
        [3] => 4
    )

       

</div>

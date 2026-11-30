<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/queue/copy.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Queue::copy

Returns a shallow copy of the queue

# Description

    Ds\Queue Ds\Queue::copy()

Returns a shallow copy of the queue.

# Parameters

# Return Values

Returns a shallow copy of the queue.

# Examples

<div class="example">

<div class="title">

`Ds\Queue::copy` example

</div>

```
<?php
$a = new \Ds\Queue([1, 2, 3]);
$b = $a->copy();

// Updating the copy doesn't affect the original
$b->push(4);

print_r($a);
print_r($b);
?>

   
```

    Ds\Queue Object
    (
        [0] => 1
        [1] => 2
        [2] => 3
    )
    Ds\Queue Object
    (
        [0] => 1
        [1] => 2
        [2] => 3
        [3] => 4
    )

       

</div>

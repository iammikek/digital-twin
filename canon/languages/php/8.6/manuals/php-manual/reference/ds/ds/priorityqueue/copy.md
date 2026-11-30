<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/priorityqueue/copy.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\PriorityQueue::copy

Returns a shallow copy of the queue

# Description

    Ds\PriorityQueue Ds\PriorityQueue::copy()

Returns a shallow copy of the queue.

# Parameters

# Return Values

Returns a shallow copy of the queue.

# Examples

<div class="example">

<div class="title">

`Ds\PriorityQueue::copy` example

</div>

```
<?php
$queue = new \Ds\PriorityQueue();

$queue->push("a",  5);
$queue->push("b", 15);
$queue->push("c", 10);

print_r($queue->copy());
?>

   
```

    Ds\PriorityQueue Object
    (
        [0] => b
        [1] => c
        [2] => a
    )

       

</div>

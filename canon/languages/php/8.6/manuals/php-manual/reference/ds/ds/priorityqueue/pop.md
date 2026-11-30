<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/priorityqueue/pop.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\PriorityQueue::pop

Removes and returns the value with the highest priority

# Description

    mixed Ds\PriorityQueue::pop()

Removes and returns the value at the front of the queue, ie. the value with the highest priority.

> [!NOTE]
> Values with equal priority fall back to FIFO (first in first out).

# Parameters

# Return Values

The removed value which was at the front of the queue.

# Errors/Exceptions

`UnderflowException` if empty.

# Examples

<div class="example">

<div class="title">

`Ds\PriorityQueue::pop` example

</div>

```
<?php
$queue = new \Ds\PriorityQueue();

$queue->push("a",  5);
$queue->push("b", 15);
$queue->push("c", 10);

print_r($queue->pop());
print_r($queue->pop());
print_r($queue->pop());
?>

   
```

    string(1) "a"
    string(1) "b"
    string(1) "c"

       

</div>

<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/priorityqueue/peek.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\PriorityQueue::peek

Returns the value at the front of the queue

# Description

    mixed Ds\PriorityQueue::peek()

Returns the value at the front of the queue, but does not remove it.

# Parameters

# Return Values

The value at the front of the queue.

# Errors/Exceptions

`UnderflowException` if empty.

# Examples

<div class="example">

<div class="title">

`Ds\PriorityQueue::peek` example

</div>

```
<?php
$queue = new \Ds\PriorityQueue();

$queue->push("a",  5);
$queue->push("b", 15);
$queue->push("c", 10);

var_dump($queue->peek());
?>

   
```

    string(1) "b"

       

</div>

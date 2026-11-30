<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/priorityqueue/clear.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\PriorityQueue::clear

Removes all values

# Description

    void Ds\PriorityQueue::clear()

Removes all values from the queue.

# Parameters

# Return Values

# Examples

<div class="example">

<div class="title">

`Ds\PriorityQueue::clear` example

</div>

```
<?php
$queue = new \Ds\PriorityQueue();

$queue->push("a",  5);
$queue->push("b", 15);
$queue->push("c", 10);

$queue->clear();
print_r($queue);
?>

   
```

    Ds\PriorityQueue Object
    (
    )

       

</div>

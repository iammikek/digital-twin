<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/priorityqueue/push.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\PriorityQueue::push

Pushes values into the queue

# Description

    void Ds\PriorityQueue::push(mixed $value, int $priority)

Pushes a `value` with a given `priority` into the queue.

# Parameters

`value`  
The value to push into the queue.

`priority`  
The priority associated with the value.

# Return Values

# Examples

<div class="example">

<div class="title">

`Ds\PriorityQueue::push` example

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

    string(1) "b"
    string(1) "c"
    string(1) "a"

       

</div>

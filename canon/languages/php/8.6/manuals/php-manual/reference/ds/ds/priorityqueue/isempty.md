<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/priorityqueue/isempty.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\PriorityQueue::isEmpty

Returns whether the queue is empty

# Description

    bool Ds\PriorityQueue::isEmpty()

Returns whether the queue is empty.

# Parameters

# Return Values

Returns `true` if the queue is empty, `false` otherwise.

# Examples

<div class="example">

<div class="title">

`Ds\PriorityQueue::isEmpty` example

</div>

```
<?php
$a = new \Ds\PriorityQueue();
$b = new \Ds\PriorityQueue();

$a->push("a",  5);
$a->push("b", 15);
$a->push("c", 10);

var_dump($a->isEmpty());
var_dump($b->isEmpty());
?>

   
```

    bool(false)
    bool(true)

       

</div>

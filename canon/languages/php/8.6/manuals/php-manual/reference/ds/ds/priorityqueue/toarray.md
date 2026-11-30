<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/priorityqueue/toarray.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\PriorityQueue::toArray

Converts the queue to an

array

# Description

    array Ds\PriorityQueue::toArray()

Converts the queue to an `array`.

> [!NOTE]
> This method is not destructive.

> [!NOTE]
> Casting to an `array` is not supported yet.

# Parameters

# Return Values

An `array` containing all the values in the same order as the queue.

# Examples

<div class="example">

<div class="title">

`Ds\PriorityQueue::toArray` example

</div>

```
<?php
$queue = new \Ds\PriorityQueue();

$queue->push("a",  5);
$queue->push("b", 15);
$queue->push("c", 10);

var_dump($queue->toArray());
?>

   
```

    array(3) {
      [0]=>
      string(1) "b"
      [1]=>
      string(1) "c"
      [2]=>
      string(1) "a"
    }

       

</div>

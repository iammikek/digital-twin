<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/queue/pop.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Queue::pop

Removes and returns the value at the front of the queue

# Description

    mixed Ds\Queue::pop()

Removes and returns the value at the front of the queue.

# Parameters

# Return Values

The removed value which was at the front of the queue.

# Errors/Exceptions

`UnderflowException` if empty.

# Examples

<div class="example">

<div class="title">

`Ds\Queue::pop` example

</div>

```
<?php
$queue = new \Ds\Queue();

$queue->push("a");
$queue->push("b");
$queue->push("c");

var_dump($queue->pop());
var_dump($queue->pop());
var_dump($queue->pop());
?>

   
```

    string(1) "a"
    string(1) "b"
    string(1) "c"

       

</div>

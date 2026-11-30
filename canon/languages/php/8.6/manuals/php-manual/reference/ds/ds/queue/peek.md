<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/queue/peek.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Queue::peek

Returns the value at the front of the queue

# Description

    mixed Ds\Queue::peek()

Returns the value at the front of the queue, but does not remove it.

# Parameters

# Return Values

The value at the front of the queue.

# Errors/Exceptions

`UnderflowException` if empty.

# Examples

<div class="example">

<div class="title">

`Ds\Queue::peek` example

</div>

```
<?php
$queue = new \Ds\Queue();

$queue->push("a");
$queue->push("b");
$queue->push("c");

var_dump($queue->peek());
?>

   
```

    string(1) "a"

       

</div>

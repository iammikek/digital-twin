<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/queue/push.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Queue::push

Pushes values into the queue

# Description

    void Ds\Queue::push(mixed $values)

Pushes `values` into the queue.

# Parameters

`values`  
The values to push into the queue.

# Return Values

# Examples

<div class="example">

<div class="title">

`Ds\Queue::push` example

</div>

```
<?php
$queue = new \Ds\Queue();

$queue->push("a");
$queue->push("b");
$queue->push("c", "d");
$queue->push(...["e", "f"]);

print_r($queue);
?>

   
```

    Ds\Queue Object
    (
        [0] => a
        [1] => b
        [2] => c
        [3] => d
        [4] => e
        [5] => f
    )

       

</div>

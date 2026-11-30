<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/queue/clear.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Queue::clear

Removes all values

# Description

    void Ds\Queue::clear()

Removes all values from the queue.

# Parameters

# Return Values

# Examples

<div class="example">

<div class="title">

`Ds\Queue::clear` example

</div>

```
<?php
$queue = new \Ds\Queue([1, 2, 3]);
print_r($queue);

$queue->clear();
print_r($queue);
?>

   
```

    Ds\Queue Object
    (
        [0] => 1
        [1] => 2
        [2] => 3
    )
    Ds\Queue Object
    (
    )

       

</div>

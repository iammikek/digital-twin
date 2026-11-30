<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/queue/capacity.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Queue::capacity

Returns the current capacity

# Description

    int Ds\Queue::capacity()

Returns the current capacity.

# Parameters

# Return Values

The current capacity.

# Examples

<div class="example">

<div class="title">

`Ds\Queue::capacity` example

</div>

```
<?php
$queue = new \Ds\Queue();
var_dump($queue->capacity());

$queue->push(...range(1, 50));
var_dump($queue->capacity());
?>

   
```

    int(8)
    int(64)

       

</div>

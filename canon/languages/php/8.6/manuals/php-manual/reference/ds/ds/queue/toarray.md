<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/queue/toarray.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Queue::toArray

Converts the queue to an

array

# Description

    array Ds\Queue::toArray()

Converts the queue to an `array`.

> [!NOTE]
> Casting to an `array` is not supported yet.

> [!NOTE]
> This method is not destructive.

# Parameters

# Return Values

An `array` containing all the values in the same order as the queue.

# Examples

<div class="example">

<div class="title">

`Ds\Queue::toArray` example

</div>

```
<?php
$queue = new \Ds\Queue([1, 2, 3]);

var_dump($queue->toArray());
?>

   
```

    array(3) {
      [0]=>
      int(1)
      [1]=>
      int(2)
      [2]=>
      int(3)
    }

       

</div>

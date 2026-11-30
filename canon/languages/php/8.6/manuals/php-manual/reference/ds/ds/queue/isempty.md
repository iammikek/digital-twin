<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/queue/isempty.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Queue::isEmpty

Returns whether the queue is empty

# Description

    bool Ds\Queue::isEmpty()

Returns whether the queue is empty.

# Parameters

# Return Values

Returns `true` if the queue is empty, `false` otherwise.

# Examples

<div class="example">

<div class="title">

`Ds\Queue::isEmpty` example

</div>

```
<?php
$a = new \Ds\Queue([1, 2, 3]);
$b = new \Ds\Queue();

var_dump($a->isEmpty());
var_dump($b->isEmpty());
?>

   
```

    bool(false)
    bool(true)

       

</div>

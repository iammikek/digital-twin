<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/queue/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Queue::\_\_construct

Creates a new instance

# Description

public

Ds\Queue::\_\_construct

mixed

values

Creates a new instance, using either a `traversable` object or an `array` for the initial `values`.

# Parameters

`values`  
A traversable object or an `array` to use for the initial values.

# Examples

<div class="example">

<div class="title">

`Ds\Queue::__construct` example

</div>

```
<?php
$queue = new \Ds\Queue();
var_dump($queue);


$queue = new \Ds\Queue([1, 2, 3]);
var_dump($queue);
?>

   
```

    object(Ds\Queue)#2 (0) {
    }
    object(Ds\Queue)#2 (3) {
      [0]=>
      int(1)
      [1]=>
      int(2)
      [2]=>
      int(3)
    }

       

</div>

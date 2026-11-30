<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/deque/pop.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Deque::pop

Removes and returns the last value

# Description

    mixed Ds\Deque::pop()

Removes and returns the last value.

# Parameters

# Return Values

The removed last value.

# Errors/Exceptions

`UnderflowException` if empty.

# Examples

<div class="example">

<div class="title">

`Ds\Deque::pop` example

</div>

```
<?php
$deque = new \Ds\Deque([1, 2, 3]);

var_dump($deque->pop());
var_dump($deque->pop());
var_dump($deque->pop());
?>

   
```

    int(3)
    int(2)
    int(1)

       

</div>

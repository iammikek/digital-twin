<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/deque/last.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Deque::last

Returns the last value

# Description

    mixed Ds\Deque::last()

Returns the last value in the deque.

# Parameters

# Return Values

The last value in the deque.

# Errors/Exceptions

`UnderflowException` if empty.

# Examples

<div class="example">

<div class="title">

`Ds\Deque::last` example

</div>

```
<?php
$deque = new \Ds\Deque([1, 2, 3]);
var_dump($deque->last());
?>

   
```

    int(3)

       

</div>

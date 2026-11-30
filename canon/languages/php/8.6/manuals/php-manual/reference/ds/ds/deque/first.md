<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/deque/first.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Deque::first

Returns the first value in the deque

# Description

    mixed Ds\Deque::first()

Returns the first value in the deque.

# Parameters

# Return Values

The first value in the deque.

# Errors/Exceptions

`UnderflowException` if empty.

# Examples

<div class="example">

<div class="title">

`Ds\Deque::first` example

</div>

```
<?php
$deque = new \Ds\Deque([1, 2, 3]);
var_dump($deque->first());
?>

   
```

    int(1)

       

</div>

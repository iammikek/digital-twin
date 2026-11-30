<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/deque/shift.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Deque::shift

Removes and returns the first value

# Description

    mixed Ds\Deque::shift()

Removes and returns the first value.

# Parameters

# Return Values

The first value, which was removed.

# Errors/Exceptions

`UnderflowException` if empty.

# Examples

<div class="example">

<div class="title">

`Ds\Deque::shift` example

</div>

```
<?php
$deque = new \Ds\Deque(["a", "b", "c"]);

var_dump($deque->shift());
var_dump($deque->shift());
var_dump($deque->shift());
?>

   
```

    string(1) "a"
    string(1) "b"
    string(1) "c"

       

</div>

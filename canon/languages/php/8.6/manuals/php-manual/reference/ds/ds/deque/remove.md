<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/deque/remove.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Deque::remove

Removes and returns a value by index

# Description

    mixed Ds\Deque::remove(int $index)

Removes and returns a value by index.

# Parameters

`index`  
The index of the value to remove.

# Return Values

The value that was removed.

# Errors/Exceptions

`OutOfRangeException` if the index is not valid.

# Examples

<div class="example">

<div class="title">

`Ds\Deque::remove` example

</div>

```
<?php
$deque = new \Ds\Deque(["a", "b", "c"]);

var_dump($deque->remove(1));
var_dump($deque->remove(0));
var_dump($deque->remove(0));
?>

   
```

    string(1) "b"
    string(1) "a"
    string(1) "c"

       

</div>

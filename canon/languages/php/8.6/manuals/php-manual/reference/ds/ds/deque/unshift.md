<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/deque/unshift.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Deque::unshift

Adds values to the front of the deque

# Description

    void Ds\Deque::unshift([mixed $values])

Adds values to the front of the deque, moving all the current values forward to make room for the new values.

# Parameters

`values`  
The values to add to the front of the deque.

> [!NOTE]
> Multiple values will be added in the same order that they are passed.

# Return Values

# Examples

<div class="example">

<div class="title">

`Ds\Deque::unshift` example

</div>

```
<?php
$deque = new \Ds\Deque([1, 2, 3]);

$deque->unshift("a");
$deque->unshift("b", "c");

print_r($deque);
?>

   
```

    Ds\Deque Object
    (
        [0] => b
        [1] => c
        [2] => a
        [3] => 1
        [4] => 2
        [5] => 3
    )

       

</div>

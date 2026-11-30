<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/deque/push.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Deque::push

Adds values to the end of the deque

# Description

    void Ds\Deque::push(mixed $values)

Adds values to the end of the deque.

# Parameters

`values`  
The values to add.

# Return Values

# Examples

<div class="example">

<div class="title">

`Ds\Deque::push` example

</div>

```
<?php
$deque = new \Ds\Deque();

$deque->push("a");
$deque->push("b");
$deque->push("c", "d");
$deque->push(...["e", "f"]);

print_r($deque);
?>

   
```

    Ds\Deque Object
    (
        [0] => a
        [1] => b
        [2] => c
        [3] => d
        [4] => e
        [5] => f
    )

       

</div>

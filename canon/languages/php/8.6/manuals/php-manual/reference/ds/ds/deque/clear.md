<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/deque/clear.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Deque::clear

Removes all values from the deque

# Description

    void Ds\Deque::clear()

Removes all values from the deque.

# Parameters

# Return Values

# Examples

<div class="example">

<div class="title">

`Ds\Deque::clear` example

</div>

```
<?php
$deque = new \Ds\Deque([1, 2, 3]);
print_r($deque);

$deque->clear();
print_r($deque);
?>

   
```

    Ds\Deque Object
    (
        [0] => 1
        [1] => 2
        [2] => 3
    )
    Ds\Deque Object
    (
    )

       

</div>

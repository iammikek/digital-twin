<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/deque/reverse.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Deque::reverse

Reverses the deque in-place

# Description

    void Ds\Deque::reverse()

Reverses the deque in-place.

# Parameters

# Return Values

# Examples

<div class="example">

<div class="title">

`Ds\Deque::reverse` example

</div>

```
<?php
$deque = new \Ds\Deque(["a", "b", "c"]);
$deque->reverse();

print_r($deque);
?>

   
```

    Ds\Deque Object
    (
        [0] => c
        [1] => b
        [2] => a
    )

       

</div>
